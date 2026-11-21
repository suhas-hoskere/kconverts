import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.optimizer import pdf_to_pdfa


class PdfaToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="PDF to PDF/A",
            subtitle="Standardize PDF documents for long-term archiving and legal ISO compliance.",
            icon="🏛️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to PDF/A")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file for PDF/A conversion",
            subtitle="Sanitizes fonts and prepares document for permanent archiving",
            allow_multiple=False
        )
        self.drop_zone.setFixedHeight(120)
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        vbox = QVBoxLayout(info_frame)
        vbox.setSpacing(10)

        h_lbl = QLabel("About PDF/A Archival Standard:")
        h_lbl.setStyleSheet("color: #F8FAFC; font-weight: 700; font-size: 14px;")
        vbox.addWidget(h_lbl)

        desc_lbl = QLabel(
            "• PDF/A is an ISO-standardized version of PDF specialized for digital preservation.\n"
            "• Embeds all fonts and color profiles so the document looks identical 50 years from now.\n"
            "• Disables active elements like JavaScript, external links, and audio/video for security.\n"
            "• Complies with strict legal, court, university, and government archiving mandates."
        )
        desc_lbl.setStyleSheet("color: #94A3B8; font-size: 13px; line-height: 1.5;")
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

        default_out = os.path.splitext(self.selected_file)[0] + "_pdfa.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save PDF/A Document", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(pdf_to_pdfa, self.selected_file, out_path)
