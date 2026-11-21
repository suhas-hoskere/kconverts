import os
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout,
    QHBoxLayout, QSpinBox, QComboBox, QRadioButton, QButtonGroup,
    QLineEdit, QPushButton
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import get_pdf_page_count
from src.engine.editor import crop_pdf


class CropToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Crop PDF",
            subtitle="Trim margins and adjust document boundaries across all or selected pages.",
            icon="📐",
            parent=parent
        )
        self.selected_file = ""
        self.total_pages = 0
        self.action_btn.setText("Crop & Save PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to crop margins",
            subtitle="Trim white borders or cut page boundaries",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 2px 0;")
        self.content_layout.addWidget(self.file_info)

        # Margins Adjustment Frame
        margins_frame = QFrame()
        margins_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        m_vbox = QVBoxLayout(margins_frame)
        m_vbox.setSpacing(14)

        # Presets Row
        preset_row = QHBoxLayout()
        preset_row.addWidget(QLabel("Margin Presets:"))

        p10_btn = QPushButton("Trim 10 pt (~3.5mm)")
        p10_btn.setProperty("class", "secondary-btn")
        p10_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        p10_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        p10_btn.clicked.connect(lambda: self._set_margins(10, 10, 10, 10))
        preset_row.addWidget(p10_btn)

        p25_btn = QPushButton("Trim 25 pt (~9mm)")
        p25_btn.setProperty("class", "secondary-btn")
        p25_btn.clicked.connect(lambda: self._set_margins(25, 25, 25, 25))
        preset_row.addWidget(p25_btn)

        p50_btn = QPushButton("Trim 50 pt (~18mm)")
        p50_btn.setProperty("class", "secondary-btn")
        p50_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        p50_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        p50_btn.clicked.connect(lambda: self._set_margins(50, 50, 50, 50))
        preset_row.addWidget(p50_btn)

        reset_btn = QPushButton("Reset to 0")
        reset_btn.setProperty("class", "secondary-btn")
        reset_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        reset_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        reset_btn.clicked.connect(lambda: self._set_margins(0, 0, 0, 0))
        preset_row.addWidget(reset_btn)

        preset_row.addStretch()
        m_vbox.addLayout(preset_row)

        # 4-side margin spinboxes
        grid_row = QHBoxLayout()

        grid_row.addWidget(QLabel("Top (pt):"))
        self.top_spin = QSpinBox()
        self.top_spin.setRange(0, 300)
        self.top_spin.setValue(0)
        grid_row.addWidget(self.top_spin)

        grid_row.addSpacing(16)
        grid_row.addWidget(QLabel("Bottom (pt):"))
        self.bottom_spin = QSpinBox()
        self.bottom_spin.setRange(0, 300)
        self.bottom_spin.setValue(0)
        grid_row.addWidget(self.bottom_spin)

        grid_row.addSpacing(16)
        grid_row.addWidget(QLabel("Left (pt):"))
        self.left_spin = QSpinBox()
        self.left_spin.setRange(0, 300)
        self.left_spin.setValue(0)
        grid_row.addWidget(self.left_spin)

        grid_row.addSpacing(16)
        grid_row.addWidget(QLabel("Right (pt):"))
        self.right_spin = QSpinBox()
        self.right_spin.setRange(0, 300)
        self.right_spin.setValue(0)
        grid_row.addWidget(self.right_spin)

        grid_row.addStretch()
        m_vbox.addLayout(grid_row)

        # Page Target Row
        page_row = QHBoxLayout()
        page_row.addWidget(QLabel("Target Pages:"))
        self.btn_group = QButtonGroup(self)

        self.radio_all = QRadioButton("All Pages")
        self.radio_all.setChecked(True)
        self.btn_group.addButton(self.radio_all)
        page_row.addWidget(self.radio_all)

        self.radio_custom = QRadioButton("Custom Pages:")
        self.btn_group.addButton(self.radio_custom)
        page_row.addWidget(self.radio_custom)

        self.pages_input = QLineEdit()
        self.pages_input.setPlaceholderText("e.g. 1-3, 5")
        self.pages_input.setEnabled(False)
        self.pages_input.setFixedWidth(160)
        page_row.addWidget(self.pages_input)

        self.radio_custom.toggled.connect(self.pages_input.setEnabled)
        page_row.addStretch()
        m_vbox.addLayout(page_row)

        self.content_layout.addWidget(margins_frame)

    def _set_margins(self, top: int, bottom: int, left: int, right: int):
        self.top_spin.setValue(top)
        self.bottom_spin.setValue(bottom)
        self.left_spin.setValue(left)
        self.right_spin.setValue(right)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            self.total_pages = get_pdf_page_count(self.selected_file)
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Ready: {base} ({self.total_pages} pages)")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        top = float(self.top_spin.value())
        bottom = float(self.bottom_spin.value())
        left = float(self.left_spin.value())
        right = float(self.right_spin.value())

        if top == 0 and bottom == 0 and left == 0 and right == 0:
            QMessageBox.warning(self, "No Crop", "Please specify at least one margin to trim.")
            return

        pages_spec = "all" if self.radio_all.isChecked() else self.pages_input.text().strip()
        if not pages_spec:
            QMessageBox.warning(self, "Missing Range", "Please enter a valid page range (e.g. 1-3).")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_cropped.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Cropped PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(crop_pdf, self.selected_file, out_path, top, bottom, left, right, pages_spec)
