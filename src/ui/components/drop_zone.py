import os
from typing import List
from PyQt6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton, QFileDialog
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QDragEnterEvent, QDropEvent, QCursor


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

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(10)

        icon_label = QLabel("📥")
        icon_label.setStyleSheet("font-size: 32px; background: transparent;")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(icon_label)

        self.title_label = QLabel(title)
        self.title_label.setProperty("class", "tool-title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.title_label)

        sub_label = QLabel(subtitle)
        sub_label.setProperty("class", "tool-desc")
        sub_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(sub_label)

        browse_btn = QPushButton("Browse Files")
        browse_btn.setProperty("class", "secondary-btn")
        browse_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        browse_btn.setFixedWidth(140)
        browse_btn.clicked.connect(self._open_file_dialog)
        layout.addWidget(browse_btn, alignment=Qt.AlignmentFlag.AlignCenter)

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
            self.files_selected.emit(paths)

    def _open_file_dialog(self):
        if self.allow_multiple:
            files, _ = QFileDialog.getOpenFileNames(self, "Select Files", "", self.file_filter)
        else:
            file, _ = QFileDialog.getOpenFileName(self, "Select File", "", self.file_filter)
            files = [file] if file else []

        if files:
            self.files_selected.emit(files)
