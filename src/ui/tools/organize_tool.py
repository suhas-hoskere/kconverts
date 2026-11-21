import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QLabel, QHBoxLayout, QPushButton
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.ui.components.page_organizer import PageOrganizerGrid
from src.engine.organizer import organize_pages


class OrganizeToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Organize PDF Pages",
            subtitle="Visually sort, reorder, rotate, or delete individual pages from your document.",
            icon="🗂️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Save Organized PDF")

        # Top controls
        top_ctrl = QHBoxLayout()
        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF to organize pages",
            subtitle="Select a PDF to preview and rearrange its pages",
            allow_multiple=False
        )
        self.drop_zone.setFixedHeight(120)
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        # Page grid
        self.grid_widget = PageOrganizerGrid()
        self.content_layout.addWidget(self.grid_widget, stretch=1)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            self.grid_widget.load_pdf(self.selected_file)

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        orders = self.grid_widget.get_page_order_rotations()
        if not orders:
            QMessageBox.warning(self, "Empty Document", "All pages were deleted. Keep at least one page.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_organized.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Organized PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(organize_pages, self.selected_file, out_path, orders)
