import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout, QHBoxLayout, QComboBox
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import get_pdf_page_count, nup_pdf


class NupToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="N-Up & Booklet Maker",
            subtitle="Combine multiple pages per sheet (2-Up or 4-Up) to create study handouts and booklets.",
            icon="📑",
            parent=parent
        )
        self.selected_file = ""
        self.total_pages = 0
        self.action_btn.setText("Generate N-Up PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file for N-Up imposition",
            subtitle="Fit 2 or 4 pages onto single sheets",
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
        row.addWidget(QLabel("Layout Arrangement:"))
        self.layout_combo = QComboBox()
        self.layout_combo.addItem("2 Pages per Sheet (Side-by-side Landscape)", 2)
        self.layout_combo.addItem("4 Pages per Sheet (2x2 Grid Portrait)", 4)
        row.addWidget(self.layout_combo)
        row.addStretch()
        vbox.addLayout(row)

        desc_lbl = QLabel("Perfect for printing presentation handouts, exam notes, and pocket reference guides while cutting paper usage.")
        desc_lbl.setStyleSheet("color: #94A3B8; font-size: 12px;")
        vbox.addWidget(desc_lbl)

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

        nup_val = int(self.layout_combo.currentData())
        default_out = os.path.splitext(self.selected_file)[0] + f"_{nup_val}up.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save N-Up PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(nup_pdf, self.selected_file, out_path, nup_val)
