import os
from typing import List
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QListWidget, QListWidgetItem
)
from PyQt6.QtCore import Qt, pyqtSignal
from src.engine.organizer import get_pdf_page_count


class FileListWidget(QWidget):
    files_changed = pyqtSignal(list)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.file_paths: List[str] = []

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # Header bar
        header_layout = QHBoxLayout()
        self.count_label = QLabel("Selected Files (0)")
        self.count_label.setStyleSheet("font-weight: 700; font-size: 13px; color: #A1A1AA;")
        header_layout.addWidget(self.count_label)
        header_layout.addStretch()

        clear_btn = QPushButton("Clear All")
        clear_btn.setStyleSheet("color: #EF4444; background: transparent; border: none; font-size: 12px; font-weight: 600; padding: 4px 8px;")
        clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        clear_btn.clicked.connect(self.clear_files)
        header_layout.addWidget(clear_btn)
        layout.addLayout(header_layout)

        # List Widget
        self.list_widget = QListWidget()
        self.list_widget.setFixedHeight(180)
        self.list_widget.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        layout.addWidget(self.list_widget)

        # Reorder actions
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        up_btn = QPushButton("▲ Move Up")
        up_btn.setObjectName("SecondaryBtn")
        up_btn.setProperty("class", "secondary-btn")
        up_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        up_btn.clicked.connect(self._move_up)
        btn_layout.addWidget(up_btn)

        down_btn = QPushButton("▼ Move Down")
        down_btn.setObjectName("SecondaryBtn")
        down_btn.setProperty("class", "secondary-btn")
        down_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        down_btn.clicked.connect(self._move_down)
        btn_layout.addWidget(down_btn)

        remove_btn = QPushButton("✖ Remove")
        remove_btn.setObjectName("SecondaryBtn")
        remove_btn.setProperty("class", "secondary-btn")
        remove_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        remove_btn.clicked.connect(self._remove_selected)
        btn_layout.addWidget(remove_btn)

        btn_layout.addStretch()
        layout.addLayout(btn_layout)

    def add_files(self, paths: List[str]):
        for p in paths:
            if p not in self.file_paths and os.path.exists(p):
                self.file_paths.append(p)
        self._refresh_list()

    def set_files(self, paths: List[str]):
        self.file_paths = [p for p in paths if os.path.exists(p)]
        self._refresh_list()

    def get_files(self) -> List[str]:
        return list(self.file_paths)

    def clear_files(self):
        self.file_paths.clear()
        self._refresh_list()

    def _refresh_list(self):
        self.list_widget.clear()
        for idx, p in enumerate(self.file_paths):
            name = os.path.basename(p)
            size_mb = os.path.getsize(p) / (1024 * 1024)
            size_str = f"{size_mb:.2f} MB" if size_mb >= 1.0 else f"{size_mb*1024:.0f} KB"

            extra = ""
            if p.lower().endswith(".pdf"):
                try:
                    pages = get_pdf_page_count(p)
                    extra = f"  •  {pages} page{'s' if pages != 1 else ''}"
                except Exception:
                    pass

            item_text = f"  {idx + 1}.  {name}    ({size_str}{extra})"
            item = QListWidgetItem(item_text)
            self.list_widget.addItem(item)

        self.count_label.setText(f"Selected Files ({len(self.file_paths)})")
        self.files_changed.emit(self.file_paths)

    def _move_up(self):
        row = self.list_widget.currentRow()
        if row > 0:
            self.file_paths[row], self.file_paths[row - 1] = self.file_paths[row - 1], self.file_paths[row]
            self._refresh_list()
            self.list_widget.setCurrentRow(row - 1)

    def _move_down(self):
        row = self.list_widget.currentRow()
        if 0 <= row < len(self.file_paths) - 1:
            self.file_paths[row], self.file_paths[row + 1] = self.file_paths[row + 1], self.file_paths[row]
            self._refresh_list()
            self.list_widget.setCurrentRow(row + 1)

    def _remove_selected(self):
        row = self.list_widget.currentRow()
        if 0 <= row < len(self.file_paths):
            del self.file_paths[row]
            self._refresh_list()
