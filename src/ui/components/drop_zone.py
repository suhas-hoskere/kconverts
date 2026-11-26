import os
from typing import List
from PyQt6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton, QFileDialog
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QDragEnterEvent, QDropEvent, QCursor
from src.ui.components.glass_button import GlassButton


class DropZoneWidget(QFrame):
    files_selected = pyqtSignal(list)  # emits List[str]

    def __init__(
        self,
        title: str = "Drag & Drop PDF file(s) here",
        subtitle: str = "or click browse to select from your computer",
        file_filter: str = "PDF Files (*.pdf)",
        allow_multiple: bool = True,
        parent=None
    ):
        super().__init__(parent)
        self.setObjectName("DropZone")
        self.setProperty("class", "drop-zone")
        self.setAcceptDrops(True)
        self.file_filter = file_filter
        self.allow_multiple = allow_multiple
        self.initial_title = title
        self.initial_subtitle = subtitle
        self.setFixedHeight(150)
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setContentsMargins(24, 16, 24, 16)
        layout.setSpacing(6)

        self.icon_label = QLabel("📁")
        self.icon_label.setStyleSheet("font-size: 28px; background: transparent; padding-bottom: 2px;")
        self.icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.icon_label)

        self.title_label = QLabel(title)
        self.title_label.setProperty("class", "tool-title")
        self.title_label.setStyleSheet("font-size: 14px; font-weight: 700; color: #FFFFFF; background: transparent;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.title_label)

        self.sub_label = QLabel(subtitle)
        self.sub_label.setProperty("class", "tool-desc")
        self.sub_label.setStyleSheet("font-size: 12px; color: #A1A1AA; background: transparent;")
        self.sub_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.sub_label)

        self.browse_btn = GlassButton("Browse Files")
        self.browse_btn.setObjectName("SecondaryBtn")
        self.browse_btn.setProperty("class", "secondary-btn")
        self.browse_btn.setFixedWidth(130)
        self.browse_btn.setFixedHeight(34)
        self.browse_btn.clicked.connect(self._open_file_dialog)
        layout.addWidget(self.browse_btn, alignment=Qt.AlignmentFlag.AlignCenter)

    def set_loaded_file(self, file_path: str):
        if not file_path or not os.path.exists(file_path):
            return
        filename = os.path.basename(file_path)
        size_bytes = os.path.getsize(file_path)
        size_mb = size_bytes / (1024 * 1024)
        size_str = f"{size_mb:.2f} MB" if size_mb >= 1.0 else f"{size_bytes / 1024:.1f} KB"

        pages_str = ""
        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".pdf":
            try:
                import pymupdf
                doc = pymupdf.open(file_path)
                count = len(doc)
                doc.close()
                pages_str = f"  •  {count} {'Page' if count == 1 else 'Pages'}"
            except Exception:
                pass
        
        self.icon_label.setText("📄")
        self.title_label.setText(f"{filename}")
        self.title_label.setStyleSheet("font-size: 15px; font-weight: 700; color: #FFFFFF; background: transparent;")
        self.sub_label.setText(f"{size_str}{pages_str}  •  Ready to process")
        self.sub_label.setStyleSheet("font-size: 12px; color: #34D399; font-weight: 600; background: transparent;")
        self.browse_btn.setText("Change File")
        self.setProperty("loaded", "true")
        self.style().unpolish(self)
        self.style().polish(self)

    def reset(self):
        self.icon_label.setText("📁")
        self.title_label.setText(self.initial_title)
        self.title_label.setStyleSheet("font-size: 14px; font-weight: 700; color: #FFFFFF; background: transparent;")
        self.sub_label.setText(self.initial_subtitle)
        self.sub_label.setStyleSheet("font-size: 12px; color: #A1A1AA; background: transparent;")
        self.browse_btn.setText("Browse Files")
        self.setProperty("loaded", "false")
        self.style().unpolish(self)
        self.style().polish(self)

    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.setProperty("dragOver", "true")
            self.style().unpolish(self)
            self.style().polish(self)

    def dragLeaveEvent(self, event):
        self.setProperty("dragOver", "false")
        self.style().unpolish(self)
        self.style().polish(self)

    def dropEvent(self, event: QDropEvent):
        self.setProperty("dragOver", "false")
        self.style().unpolish(self)
        self.style().polish(self)

        paths = []
        for url in event.mimeData().urls():
            p = url.toLocalFile()
            if os.path.isfile(p):
                paths.append(p)

        if paths:
            if not self.allow_multiple:
                paths = [paths[0]]
                self.set_loaded_file(paths[0])
            self.files_selected.emit(paths)

    def _open_file_dialog(self):
        if self.allow_multiple:
            files, _ = QFileDialog.getOpenFileNames(self, "Select Files", "", self.file_filter)
        else:
            file, _ = QFileDialog.getOpenFileName(self, "Select File", "", self.file_filter)
            files = [file] if file else []

        if files:
            if not self.allow_multiple:
                self.set_loaded_file(files[0])
            self.files_selected.emit(files)
