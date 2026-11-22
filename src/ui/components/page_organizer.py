import os
from typing import List, Tuple
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QGridLayout, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal, QByteArray
from PyQt6.QtGui import QPixmap, QTransform, QCursor
from src.engine.organizer import render_page_thumbnail, get_pdf_page_count


class PageCard(QFrame):
    delete_clicked = pyqtSignal(int)
    rotate_clicked = pyqtSignal(int)
    move_left_clicked = pyqtSignal(int)
    move_right_clicked = pyqtSignal(int)

    def __init__(self, original_index: int, display_num: int, pixmap: QPixmap, parent=None):
        super().__init__(parent)
        self.original_index = original_index
        self.rotation = 0
        self.base_pixmap = pixmap
        self.setFixedSize(160, 240)
        self.setProperty("class", "page-card")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        # Header: Page badge + Rotate & Delete
        top_bar = QHBoxLayout()
        self.badge = QLabel(f"Page {display_num}")
        self.badge.setStyleSheet("font-size: 11px; font-weight: bold; color: #A1A1AA; background: transparent;")
        top_bar.addWidget(self.badge)
        top_bar.addStretch()

        rot_btn = QPushButton("↻")
        rot_btn.setToolTip("Rotate 90° Clockwise")
        rot_btn.setFixedSize(26, 26)
        rot_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        rot_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        rot_btn.setStyleSheet("QPushButton { background: rgba(255, 255, 255, 0.08); color: #FFFFFF; border-radius: 4px; border: 1px solid rgba(255, 255, 255, 0.15); font-size: 14px; } QPushButton:hover { background: rgba(255, 255, 255, 0.18); border-color: rgba(255, 255, 255, 0.35); }")
        rot_btn.clicked.connect(self._on_rotate)
        top_bar.addWidget(rot_btn)

        del_btn = QPushButton("✕")
        del_btn.setToolTip("Remove Page")
        del_btn.setFixedSize(26, 26)
        del_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        del_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        del_btn.setStyleSheet("QPushButton { background: rgba(239, 68, 68, 0.15); color: #FCA5A5; border-radius: 4px; border: 1px solid rgba(239, 68, 68, 0.3); font-size: 11px; } QPushButton:hover { background: #DC2626; color: #FFFFFF; }")
        del_btn.clicked.connect(lambda: self.delete_clicked.emit(self.original_index))
        top_bar.addWidget(del_btn)
        layout.addLayout(top_bar)

        # Thumbnail Image
        self.img_label = QLabel()
        self.img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.img_label.setStyleSheet("background-color: rgba(255, 255, 255, 0.02); border: 1px solid rgba(255, 255, 255, 0.06); border-radius: 4px; padding: 2px;")
        layout.addWidget(self.img_label, stretch=1)
        self._update_pixmap_display()

        # Reorder buttons: ◄ ►
        bottom_bar = QHBoxLayout()
        left_btn = QPushButton("◀")
        left_btn.setToolTip("Move Earlier")
        left_btn.setFixedHeight(24)
        left_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        left_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        left_btn.setStyleSheet("QPushButton { background: rgba(255, 255, 255, 0.08); color: #FFFFFF; border-radius: 4px; border: 1px solid rgba(255, 255, 255, 0.15); } QPushButton:hover { background: rgba(255, 255, 255, 0.18); border-color: rgba(255, 255, 255, 0.35); }")
        left_btn.clicked.connect(lambda: self.move_left_clicked.emit(self.original_index))
        bottom_bar.addWidget(left_btn)

        right_btn = QPushButton("▶")
        right_btn.setToolTip("Move Later")
        right_btn.setFixedHeight(24)
        right_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        right_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        right_btn.setStyleSheet("QPushButton { background: rgba(255, 255, 255, 0.08); color: #FFFFFF; border-radius: 4px; border: 1px solid rgba(255, 255, 255, 0.15); } QPushButton:hover { background: rgba(255, 255, 255, 0.18); border-color: rgba(255, 255, 255, 0.35); }")
        right_btn.clicked.connect(lambda: self.move_right_clicked.emit(self.original_index))
        bottom_bar.addWidget(right_btn)
        layout.addLayout(bottom_bar)

    def _on_rotate(self):
        self.rotation = (self.rotation + 90) % 360
        self._update_pixmap_display()
        self.rotate_clicked.emit(self.original_index)

    def _update_pixmap_display(self):
        if self.base_pixmap.isNull():
            return
        if self.rotation != 0:
            transform = QTransform().rotate(self.rotation)
            rotated = self.base_pixmap.transformed(transform, Qt.TransformationMode.SmoothTransformation)
        else:
            rotated = self.base_pixmap

        scaled = rotated.scaled(130, 150, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.img_label.setPixmap(scaled)


class PageOrganizerGrid(QWidget):
    order_changed = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_pdf = ""
        # List of items: {"orig_idx": int, "rotation": int, "pixmap": QPixmap}
        self.pages_data = []

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Scroll Area for Grid
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.container = QWidget()
        self.grid = QGridLayout(self.container)
        self.grid.setSpacing(16)
        self.scroll.setWidget(self.container)
        main_layout.addWidget(self.scroll)

    def load_pdf(self, pdf_path: str):
        self.current_pdf = pdf_path
        self.pages_data.clear()

        if not os.path.exists(pdf_path):
            self.refresh_grid()
            return

        total_pages = get_pdf_page_count(pdf_path)
        for i in range(total_pages):
            try:
                png_bytes = render_page_thumbnail(pdf_path, i, dpi=60)
                pix = QPixmap()
                pix.loadFromData(QByteArray(png_bytes))
            except Exception:
                pix = QPixmap()

            self.pages_data.append({
                "orig_idx": i,
                "rotation": 0,
                "pixmap": pix
            })

        self.refresh_grid()

    def refresh_grid(self):
        # Clear grid layout
        while self.grid.count():
            item = self.grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        cols = 4  # 4 page cards per row
        for idx, p_info in enumerate(self.pages_data):
            card = PageCard(
                original_index=p_info["orig_idx"],
                display_num=idx + 1,
                pixmap=p_info["pixmap"]
            )
            card.rotation = p_info["rotation"]
            card._update_pixmap_display()

            card.delete_clicked.connect(self._remove_page)
            card.rotate_clicked.connect(self._on_card_rotated)
            card.move_left_clicked.connect(self._move_left)
            card.move_right_clicked.connect(self._move_right)

            row = idx // cols
            col = idx % cols
            self.grid.addWidget(card, row, col)

        self.order_changed.emit()

    def _remove_page(self, orig_idx: int):
        self.pages_data = [p for p in self.pages_data if p["orig_idx"] != orig_idx]
        self.refresh_grid()

    def _on_card_rotated(self, orig_idx: int):
        for p in self.pages_data:
            if p["orig_idx"] == orig_idx:
                p["rotation"] = (p["rotation"] + 90) % 360
                break
        self.order_changed.emit()

    def _move_left(self, orig_idx: int):
        idx = next((i for i, p in enumerate(self.pages_data) if p["orig_idx"] == orig_idx), -1)
        if idx > 0:
            self.pages_data[idx], self.pages_data[idx - 1] = self.pages_data[idx - 1], self.pages_data[idx]
            self.refresh_grid()

    def _move_right(self, orig_idx: int):
        idx = next((i for i, p in enumerate(self.pages_data) if p["orig_idx"] == orig_idx), -1)
        if 0 <= idx < len(self.pages_data) - 1:
            self.pages_data[idx], self.pages_data[idx + 1] = self.pages_data[idx + 1], self.pages_data[idx]
            self.refresh_grid()

    def get_page_order_rotations(self) -> List[Tuple[int, int]]:
        """Returns list of (orig_index, rotation_deg) in current user arrangement."""
        return [(p["orig_idx"], p["rotation"]) for p in self.pages_data]
