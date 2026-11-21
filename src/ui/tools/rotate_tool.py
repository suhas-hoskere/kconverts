import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QRadioButton, QButtonGroup,
    QLineEdit, QHBoxLayout, QVBoxLayout, QLabel, QFrame, QComboBox
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import rotate_pdf, get_pdf_page_count


class RotateToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Rotate PDF",
            subtitle="Rotate all pages or specific page ranges of your PDF document permanently.",
            icon="🔄",
            parent=parent
        )
        self.selected_file = ""
        self.total_pages = 0
        self.action_btn.setText("Rotate PDF")

        # Drop zone
        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF to rotate",
            subtitle="Select a PDF to rotate pages",
            allow_multiple=False
        )
        self.drop_zone.setFixedHeight(120)
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        # File status label
        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        # Options Card
        opts_frame = QFrame()
        opts_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        opts_layout = QVBoxLayout(opts_frame)
        opts_layout.setSpacing(14)

        # Rotation Angle
        angle_row = QHBoxLayout()
        angle_lbl = QLabel("Rotation Angle:")
        angle_lbl.setStyleSheet("color: #F8FAFC; font-weight: 600; font-size: 13px;")
        angle_row.addWidget(angle_lbl)

        self.angle_combo = QComboBox()
        self.angle_combo.addItem("90° Clockwise", 90)
        self.angle_combo.addItem("180° (Upside Down)", 180)
        self.angle_combo.addItem("270° Clockwise (90° Counter-Clockwise)", 270)
        self.angle_combo.setFixedWidth(280)
        angle_row.addWidget(self.angle_combo)
        angle_row.addStretch()
        opts_layout.addLayout(angle_row)

        # Pages Target Selection
        target_lbl = QLabel("Pages to Rotate:")
        target_lbl.setStyleSheet("color: #F8FAFC; font-weight: 600; font-size: 13px;")
        opts_layout.addWidget(target_lbl)

        self.btn_group = QButtonGroup(self)
        self.radio_all = QRadioButton("All pages")
        self.radio_all.setChecked(True)
        self.btn_group.addButton(self.radio_all)
        opts_layout.addWidget(self.radio_all)

        self.radio_odd = QRadioButton("Odd pages only (1, 3, 5...)")
        self.btn_group.addButton(self.radio_odd)
        opts_layout.addWidget(self.radio_odd)

        self.radio_even = QRadioButton("Even pages only (2, 4, 6...)")
        self.btn_group.addButton(self.radio_even)
        opts_layout.addWidget(self.radio_even)

        custom_row = QHBoxLayout()
        self.radio_custom = QRadioButton("Custom page range:")
        self.btn_group.addButton(self.radio_custom)
        custom_row.addWidget(self.radio_custom)

        self.range_input = QLineEdit()
        self.range_input.setPlaceholderText("e.g. 1-3, 5, 8-10")
        self.range_input.setEnabled(False)
        self.range_input.setFixedWidth(200)
        custom_row.addWidget(self.range_input)
        custom_row.addStretch()
        opts_layout.addLayout(custom_row)

        self.radio_custom.toggled.connect(self.range_input.setEnabled)

        self.content_layout.addWidget(opts_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            try:
                self.total_pages = get_pdf_page_count(self.selected_file)
                base = os.path.basename(self.selected_file)
                self.file_info.setText(f"Loaded: {base} ({self.total_pages} pages)")
            except Exception as e:
                self.file_info.setText(f"Error loading file: {e}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        angle = self.angle_combo.currentData()

        if self.radio_all.isChecked():
            pages_spec = "all"
        elif self.radio_odd.isChecked():
            pages_spec = "odd"
        elif self.radio_even.isChecked():
            pages_spec = "even"
        else:
            pages_spec = self.range_input.text().strip()
            if not pages_spec:
                QMessageBox.warning(self, "Missing Range", "Please enter a valid page range (e.g. 1-3, 5).")
                return

        default_out = os.path.splitext(self.selected_file)[0] + f"_rotated_{angle}deg.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Rotated PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(rotate_pdf, self.selected_file, out_path, angle, pages_spec)
