import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout,
    QRadioButton, QButtonGroup
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.ocr import extract_ocr_text
from src.engine.converter import pdf_to_text


class OcrToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="OCR PDF & Extract Text",
            subtitle="Extract clean text from digital PDFs or recognize scanned pages offline.",
            icon="👁️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Extract Text")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file for Text Extraction / OCR",
            subtitle="Extract selectable text or run offline neural OCR on scans",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        # Extraction mode selection frame
        opt_frame = QFrame()
        opt_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        opt_layout = QVBoxLayout(opt_frame)
        opt_layout.setSpacing(10)

        opt_lbl = QLabel("Extraction Method:")
        opt_lbl.setStyleSheet("color: #F8FAFC; font-weight: 600; font-size: 13px;")
        opt_layout.addWidget(opt_lbl)

        self.mode_group = QButtonGroup(self)

        self.radio_digital = QRadioButton("Fast Digital Text Extraction (Preserves layout & structure from digital PDFs)")
        self.radio_digital.setChecked(True)
        self.mode_group.addButton(self.radio_digital)
        opt_layout.addWidget(self.radio_digital)

        self.radio_ocr = QRadioButton("Offline Neural OCR (Best for scanned paper documents, photos, or flattened images)")
        self.mode_group.addButton(self.radio_ocr)
        opt_layout.addWidget(self.radio_ocr)

        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Ready: {base}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        is_ocr = self.radio_ocr.isChecked()
        suffix = "_ocr_text.txt" if is_ocr else "_extracted_text.txt"
        default_out = os.path.splitext(self.selected_file)[0] + suffix
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Extracted Text", default_out, "Text Files (*.txt)")
        if not out_path:
            return

        if is_ocr:
            self.run_async_task(extract_ocr_text, self.selected_file, out_path)
        else:
            self.run_async_task(pdf_to_text, self.selected_file, out_path)
