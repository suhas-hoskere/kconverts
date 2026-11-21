import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QRadioButton, QButtonGroup,
    QLineEdit, QSpinBox, QHBoxLayout, QLabel, QFrame
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import split_pdf, get_pdf_page_count


class SplitToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Split PDF",
            subtitle="Extract specific page ranges or separate every page into independent PDF files.",
            icon="✂️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Split PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop a PDF file to split",
            subtitle="Supports single multi-page PDF documents",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info_lbl = QLabel("")
        self.file_info_lbl.setStyleSheet("color: #38BDF8; font-weight: 600;")
        self.content_layout.addWidget(self.file_info_lbl)

        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 12px;")
        opt_layout = QHBoxLayout(opt_frame)
        opt_layout.setSpacing(20)

        self.btn_group = QButtonGroup(self)

        self.rad_all = QRadioButton("Extract All Pages (Individual PDFs)")
        self.rad_all.setChecked(True)
        self.btn_group.addButton(self.rad_all)
        opt_layout.addWidget(self.rad_all)

        self.rad_ranges = QRadioButton("Custom Ranges:")
        self.btn_group.addButton(self.rad_ranges)
        opt_layout.addWidget(self.rad_ranges)

        self.range_input = QLineEdit()
        self.range_input.setPlaceholderText("e.g. 1-3, 5, 7-10")
        self.range_input.setFixedWidth(160)
        opt_layout.addWidget(self.range_input)

        self.rad_fixed = QRadioButton("Fixed Chunks:")
        self.btn_group.addButton(self.rad_fixed)
        opt_layout.addWidget(self.rad_fixed)

        self.chunk_spin = QSpinBox()
        self.chunk_spin.setRange(1, 500)
        self.chunk_spin.setValue(2)
        self.chunk_spin.setSuffix(" pages")
        opt_layout.addWidget(self.chunk_spin)

        opt_layout.addStretch()
        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            try:
                pages = get_pdf_page_count(self.selected_file)
                self.file_info_lbl.setText(f"Selected: {os.path.basename(self.selected_file)} ({pages} pages)")
            except Exception:
                self.file_info_lbl.setText(f"Selected: {os.path.basename(self.selected_file)}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        out_dir = QFileDialog.getExistingDirectory(self, "Select Output Folder for Split PDFs")
        if not out_dir:
            return

        split_type = "all"
        page_ranges = ""
        fixed_size = 1

        if self.rad_ranges.isChecked():
            split_type = "ranges"
            page_ranges = self.range_input.text().strip()
            if not page_ranges:
                QMessageBox.warning(self, "Missing Range", "Please enter page ranges (e.g. 1-3, 5).")
                return
        elif self.rad_fixed.isChecked():
            split_type = "fixed"
            fixed_size = self.chunk_spin.value()

        self.run_async_task(split_pdf, self.selected_file, out_dir, split_type, page_ranges, fixed_size)
