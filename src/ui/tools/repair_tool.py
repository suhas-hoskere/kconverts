import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.optimizer import repair_pdf


class RepairToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Repair PDF",
            subtitle="Recover corrupt, unreadable, or malformed PDF documents locally.",
            icon="🩹",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Repair PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop Corrupt PDF to Repair",
            subtitle="Drop broken, damaged, or unopenable PDF files here",
            allow_multiple=False
        )
        self.drop_zone.setFixedHeight(120)
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        # Info Card
        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        info_layout = QVBoxLayout(info_frame)
        info_layout.setSpacing(10)

        h_lbl = QLabel("How FileHub Offline PDF Repair Works:")
        h_lbl.setStyleSheet("color: #F8FAFC; font-weight: 700; font-size: 14px;")
        info_layout.addWidget(h_lbl)

        desc_lbl = QLabel(
            "• Rebuilds damaged or missing cross-reference tables (XREF).\n"
            "• Recovers salvageable text, pages, and images from truncated streams.\n"
            "• Sanitizes invalid dictionary syntax and resolves circular object references.\n"
            "• Re-encodes and linearizes the document structure for fast web and desktop viewing."
        )
        desc_lbl.setStyleSheet("color: #94A3B8; font-size: 13px; line-height: 1.5;")
        info_layout.addWidget(desc_lbl)

        self.content_layout.addWidget(info_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            size_kb = os.path.getsize(self.selected_file) / 1024.0
            self.file_info.setText(f"Ready to repair: {base} ({size_kb:.1f} KB)")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_repaired.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Repaired PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(repair_pdf, self.selected_file, out_path)
