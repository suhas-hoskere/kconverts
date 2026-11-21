import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.converter import excel_to_pdf


class ExcelToPdfView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Excel to PDF",
            subtitle="Convert Microsoft Excel (.xlsx, .xls) spreadsheets directly into formatted PDF documents.",
            icon="📈",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop Excel spreadsheet here",
            subtitle="Supports .xlsx and .xls workbooks",
            file_filter="Excel Workbooks (*.xlsx *.xls)",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith((".xlsx", ".xls")):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Ready: {base}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select an Excel file first.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + ".pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(excel_to_pdf, self.selected_file, out_path)
