import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.converter import pdf_to_excel


class PdfToExcelView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="PDF to Excel",
            subtitle="Extract financial tables, spreadsheets, and tabular data from PDF into Microsoft Excel (.xlsx).",
            icon="📊",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to Excel (.xlsx)")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to extract tables",
            subtitle="Scans each page for table borders, rows, and structured cells",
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

        default_out = os.path.splitext(self.selected_file)[0] + ".xlsx"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Excel Workbook", default_out, "Excel Files (*.xlsx)")
        if not out_path:
            return

        self.run_async_task(pdf_to_excel, self.selected_file, out_path)
