import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QRadioButton, QButtonGroup,
    QVBoxLayout, QHBoxLayout, QLabel, QFrame
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.optimizer import compress_pdf


class CompressToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Compress PDF",
            subtitle="Reduce file size while optimizing for maximal quality and fast sharing.",
            icon="🗜️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Compress PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to compress",
            subtitle="Supports any PDF document with large images or embedded graphics",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info_lbl = QLabel("")
        self.file_info_lbl.setStyleSheet("color: #38BDF8; font-weight: 600;")
        self.content_layout.addWidget(self.file_info_lbl)

        # Options Container
        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 16px;")
        opt_layout = QVBoxLayout(opt_frame)
        opt_layout.setSpacing(12)

        lbl = QLabel("Choose Compression Level:")
        lbl.setStyleSheet("font-weight: 700; color: #F8FAFC;")
        opt_layout.addWidget(lbl)

        self.btn_group = QButtonGroup(self)

        self.rad_rec = QRadioButton("Recommended Compression  (Good quality, balanced compression)")
        self.rad_rec.setChecked(True)
        self.btn_group.addButton(self.rad_rec)
        opt_layout.addWidget(self.rad_rec)

        self.rad_extreme = QRadioButton("Extreme Compression  (Lowest file size, downscaled imagery)")
        self.btn_group.addButton(self.rad_extreme)
        opt_layout.addWidget(self.rad_extreme)

        self.rad_low = QRadioButton("Low Compression  (Highest quality, lossless stream optimization)")
        self.btn_group.addButton(self.rad_low)
        opt_layout.addWidget(self.rad_low)

        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            size_mb = os.path.getsize(self.selected_file) / (1024 * 1024)
            self.file_info_lbl.setText(
                f"Selected: {os.path.basename(self.selected_file)} — Current Size: {size_mb:.2f} MB"
            )

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        level = "recommended"
        if self.rad_extreme.isChecked():
            level = "extreme"
        elif self.rad_low.isChecked():
            level = "low"

        default_out = os.path.splitext(self.selected_file)[0] + "_compressed.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Compressed PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(compress_pdf, self.selected_file, out_path, level)
