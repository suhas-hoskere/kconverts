import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.converter import docx_to_pdf


class WordToPdfView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Word to PDF",
            subtitle="Convert Microsoft Word DOCX documents into standard PDF format.",
            icon="📄",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop DOCX file here",
            subtitle="Supports Microsoft Word (.docx) files",
            file_filter="Word Documents (*.docx)",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600;")
        self.content_layout.addWidget(self.file_info)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".docx"):
            self.selected_file = paths[0]
            self.file_info.setText(f"Ready: {os.path.basename(self.selected_file)}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a DOCX file first.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + ".pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save PDF Document", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(docx_to_pdf, self.selected_file, out_path)
