from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QCursor


class ToolCardWidget(QFrame):
    clicked = pyqtSignal(str)  # emits tool_id

    def __init__(self, tool_id: str, title: str, description: str, icon: str, category: str, parent=None):
        super().__init__(parent)
        self.tool_id = tool_id
        self.setProperty("class", "tool-card")
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.setFixedSize(260, 160)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        # Top row: Icon and Category badge
        top_layout = QHBoxLayout()
        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 28px; background: transparent;")
        top_layout.addWidget(icon_label)

        top_layout.addStretch()

        cat_badge = QLabel(category.upper())
        cat_badge.setStyleSheet(
            "background-color: #334155; color: #94A3B8; font-size: 10px; "
            "font-weight: 700; padding: 2px 8px; border-radius: 4px;"
        )
        top_layout.addWidget(cat_badge)
        layout.addLayout(top_layout)

        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 15px; font-weight: 700; color: #F8FAFC; background: transparent;")
        layout.addWidget(title_label)

        # Description
        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("font-size: 12px; color: #94A3B8; background: transparent; line-height: 14px;")
        layout.addWidget(desc_label)

        layout.addStretch()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.tool_id)
        super().mousePressEvent(event)
