from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QGraphicsDropShadowEffect
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QCursor, QColor


class ToolCardWidget(QFrame):
    clicked = pyqtSignal(str)  # emits tool_id

    def __init__(self, tool_id: str, title: str, description: str, icon: str, category: str, parent=None):
        super().__init__(parent)
        self.tool_id = tool_id
        self.setObjectName("ToolCard")
        self.setProperty("class", "tool-card")
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.setMinimumSize(250, 142)

        # Deep ambient glass drop shadow
        self.shadow = QGraphicsDropShadowEffect(self)
        self.shadow.setBlurRadius(24)
        self.shadow.setOffset(0, 6)
        self.shadow.setColor(QColor(0, 0, 0, 180))
        self.setGraphicsEffect(self.shadow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(10)

        # Top row: Frosted Icon Tile and Category badge
        top_layout = QHBoxLayout()

        icon_tile = QFrame()
        icon_tile.setObjectName("ToolIconTile")
        icon_tile.setProperty("class", "tool-icon-tile")
        icon_tile.setFixedSize(44, 44)
        tile_layout = QVBoxLayout(icon_tile)
        tile_layout.setContentsMargins(0, 0, 0, 0)
        tile_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 22px; background: transparent;")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tile_layout.addWidget(icon_label)
        top_layout.addWidget(icon_tile)

        top_layout.addStretch()

        cat_badge = QLabel(category.upper())
        cat_badge.setObjectName("ToolBadge")
        cat_badge.setProperty("class", "tool-badge")
        top_layout.addWidget(cat_badge, alignment=Qt.AlignmentFlag.AlignTop)
        layout.addLayout(top_layout)

        # Title
        title_label = QLabel(title)
        title_label.setProperty("class", "tool-title")
        layout.addWidget(title_label)

        # Description
        desc_label = QLabel(description)
        desc_label.setProperty("class", "tool-desc")
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)

        layout.addStretch()

    def enterEvent(self, event):
        self.shadow.setBlurRadius(36)
        self.shadow.setOffset(0, 10)
        self.shadow.setColor(QColor(0, 0, 0, 240))
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.shadow.setBlurRadius(24)
        self.shadow.setOffset(0, 6)
        self.shadow.setColor(QColor(0, 0, 0, 180))
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.tool_id)
        super().mousePressEvent(event)
