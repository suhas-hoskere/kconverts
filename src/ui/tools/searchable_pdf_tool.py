import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.ocr import make_searchable_pdf


class SearchablePdfToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Searchable PDF (OCR Layer)",
            subtitle="Embed an invisible text layer over scanned documents so you can search (Ctrl+F) and copy text.",
            icon="🔍",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Generate Searchable PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop Scanned PDF here",
            subtitle="Embeds invisible OCR text layer while preserving original scans",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setProperty("class", "file-info")
        self.content_layout.addWidget(self.file_info)

        info_frame = QFrame()
        info_frame.setProperty("class", "options-panel")
        vbox = QVBoxLayout(info_frame)
        vbox.setSpacing(10)

        h_lbl = QLabel("How Searchable PDF (Invisible OCR Layer) Works:")
        h_lbl.setProperty("class", "section-header")
        vbox.addWidget(h_lbl)

        desc_lbl = QLabel(
            "• Scans document pages to detect words and optical coordinates.\n"
            "• Injects an invisible, selectable text layer (PDF render_mode=3) precisely aligned over the scan.\n"
            "• You can search (Ctrl+F), select text with mouse, and copy-paste text inside Adobe Reader, Chrome, Edge, and all viewers.\n"
            "• Visual quality remains 100% unaltered with zero loss in resolution."
        )
        desc_lbl.setStyleSheet("color: #A1A1AA; font-size: 13px; ")
        vbox.addWidget(desc_lbl)

        self.content_layout.addWidget(info_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Ready: {base}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_searchable.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Searchable PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(make_searchable_pdf, self.selected_file, out_path)
