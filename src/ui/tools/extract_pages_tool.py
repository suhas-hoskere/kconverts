import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout, QHBoxLayout, QLineEdit
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import get_pdf_page_count, extract_pages


class ExtractPagesToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Extract Pages",
            subtitle="Extract specific pages or page ranges into a new consolidated PDF document.",
            icon="📤",
            parent=parent
        )
        self.selected_file = ""
        self.total_pages = 0
        self.action_btn.setText("Extract Pages & Save")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to extract pages",
            subtitle="Enter pages to pull into a new file",
            allow_multiple=False
        )
        self.drop_zone.setFixedHeight(120)
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        opts_frame = QFrame()
        opts_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        vbox = QVBoxLayout(opts_frame)
        vbox.setSpacing(10)

        row = QHBoxLayout()
        row.addWidget(QLabel("Pages to Extract:"))
        self.pages_input = QLineEdit()
        self.pages_input.setPlaceholderText("e.g. 1-3, 5, 8-12")
        row.addWidget(self.pages_input)
        vbox.addLayout(row)

        hint_lbl = QLabel("Enter single page numbers or ranges to preserve (e.g. '1, 3, 5-8').")
        hint_lbl.setStyleSheet("color: #94A3B8; font-size: 12px;")
        vbox.addWidget(hint_lbl)

        self.content_layout.addWidget(opts_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            self.total_pages = get_pdf_page_count(self.selected_file)
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Ready: {base} ({self.total_pages} total pages)")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        pages_to_ext = self.pages_input.text().strip()
        if not pages_to_ext:
            QMessageBox.warning(self, "Input Required", "Please enter the page numbers or ranges to extract.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_extracted.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Extracted PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(extract_pages, self.selected_file, out_path, pages_to_ext)
