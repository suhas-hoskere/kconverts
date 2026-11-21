import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout, QPushButton, QHBoxLayout
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.editor import compare_pdfs


class ComparePdfToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Compare PDFs",
            subtitle="Compare two revisions of a PDF document and generate a side-by-side textual difference audit report.",
            icon="⚖️",
            parent=parent
        )
        self.file1 = ""
        self.file2 = ""
        self.action_btn.setText("Compare Documents")

        # Two drop zones
        drop_row = QHBoxLayout()

        self.drop1 = DropZoneWidget(
            title="Original Document",
            subtitle="Select base version (PDF)",
            allow_multiple=False
        )
        self.drop1.setFixedHeight(130)
        self.drop1.files_selected.connect(self._on_file1_selected)
        drop_row.addWidget(self.drop1)

        self.drop2 = DropZoneWidget(
            title="Modified Document",
            subtitle="Select revision to compare (PDF)",
            allow_multiple=False
        )
        self.drop2.setFixedHeight(130)
        self.drop2.files_selected.connect(self._on_file2_selected)
        drop_row.addWidget(self.drop2)

        self.content_layout.addLayout(drop_row)

        self.status_lbl = QLabel("Please select both documents above.")
        self.status_lbl.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.status_lbl)

    def _on_file1_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.file1 = paths[0]
            self._update_status()

    def _on_file2_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.file2 = paths[0]
            self._update_status()

    def _update_status(self):
        f1 = os.path.basename(self.file1) if self.file1 else "(None)"
        f2 = os.path.basename(self.file2) if self.file2 else "(None)"
        self.status_lbl.setText(f"Original: {f1}  |  Modified: {f2}")

    def on_action_clicked(self):
        if not self.file1 or not self.file2:
            QMessageBox.warning(self, "Files Required", "Please select both the original and modified PDF documents.")
            return

        default_out = os.path.splitext(self.file1)[0] + "_diff_report.txt"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Comparison Audit Report", default_out, "Text Files (*.txt)")
        if not out_path:
            return

        self.run_async_task(compare_pdfs, self.file1, self.file2, out_path)
