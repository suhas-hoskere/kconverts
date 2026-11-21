import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.ui.components.file_list import FileListWidget
from src.engine.organizer import merge_pdfs


class MergeToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Merge PDF",
            subtitle="Combine multiple PDF documents into a single organized file in any order.",
            icon="📑",
            parent=parent
        )
        self.action_btn.setText("Merge PDFs")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF files to merge",
            subtitle="Select two or more files to combine them",
            allow_multiple=True
        )
        self.drop_zone.files_selected.connect(self._on_files_added)
        self.content_layout.addWidget(self.drop_zone)

        self.file_list = FileListWidget()
        self.content_layout.addWidget(self.file_list)

    def _on_files_added(self, paths):
        pdf_paths = [p for p in paths if p.lower().endswith(".pdf")]
        self.file_list.add_files(pdf_paths)

    def on_action_clicked(self):
        files = self.file_list.get_files()
        if len(files) < 2:
            QMessageBox.warning(self, "Select Files", "Please add at least 2 PDF files to merge.")
            return

        default_name = os.path.join(os.path.dirname(files[0]), "merged_document.pdf")
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Merged PDF As", default_name, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(merge_pdfs, files, out_path)
