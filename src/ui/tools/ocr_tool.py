import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.ocr import extract_ocr_text


class OcrToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="OCR PDF & Extract Text",
            subtitle="Recognize text from scanned PDF documents and image pages completely offline.",
            icon="👁️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Run Offline OCR")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file for OCR",
            subtitle="Extract text from scans using offline neural OCR model",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600;")
        self.content_layout.addWidget(self.file_info)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            self.file_info.setText(f"Ready: {os.path.basename(self.selected_file)}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_ocr_text.txt"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Extracted Text", default_out, "Text Files (*.txt)")
        if not out_path:
            return

        self.run_async_task(extract_ocr_text, self.selected_file, out_path)
