import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout,
    QHBoxLayout, QComboBox
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.optimizer import pdf_to_grayscale


class GrayscaleToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Grayscale PDF",
            subtitle="Convert color PDFs into crisp monochrome / grayscale for compact storage and printing.",
            icon="⚫",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to Grayscale")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF to convert to grayscale",
            subtitle="Remove color to shrink file sizes and save ink",
            allow_multiple=False
        )
        self.drop_zone.setFixedHeight(120)
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        # Options Frame
        opt_frame = QFrame()
        opt_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        opt_layout = QHBoxLayout(opt_frame)

        opt_layout.addWidget(QLabel("Output Resolution:"))
        self.dpi_combo = QComboBox()
        self.dpi_combo.addItem("150 DPI (Balanced & Compact)", 150)
        self.dpi_combo.addItem("200 DPI (High Clarity)", 200)
        self.dpi_combo.addItem("300 DPI (Crisp Print Quality)", 300)
        self.dpi_combo.setCurrentIndex(1)
        opt_layout.addWidget(self.dpi_combo)
        opt_layout.addStretch()

        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            size_kb = os.path.getsize(self.selected_file) / 1024.0
            self.file_info.setText(f"Ready: {base} ({size_kb:.1f} KB)")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        dpi = int(self.dpi_combo.currentData())
        default_out = os.path.splitext(self.selected_file)[0] + "_grayscale.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Grayscale PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(pdf_to_grayscale, self.selected_file, out_path, dpi)
