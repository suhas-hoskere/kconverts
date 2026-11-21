import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.converter import pdf_to_docx


class PdfToWordView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="PDF to Word",
            subtitle="Convert PDF documents to editable Microsoft Word DOCX files with high fidelity.",
            icon="📝",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to Word (.docx)")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to convert to Word",
            subtitle="Converts text, formatting, fonts, and tables into Word format",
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

        default_out = os.path.splitext(self.selected_file)[0] + ".docx"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Word Document", default_out, "Word Files (*.docx)")
        if not out_path:
            return

        self.run_async_task(pdf_to_docx, self.selected_file, out_path)
