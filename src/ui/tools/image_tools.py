import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QHBoxLayout, QLabel, QFrame, QComboBox
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.ui.components.file_list import FileListWidget
from src.engine.converter import pdf_to_images, images_to_pdf


class PdfToImagesView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="PDF to Images",
            subtitle="Extract pages into crystal-clear PNG or JPEG images at high resolution.",
            icon="🖼️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to Images")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to convert to images",
            subtitle="Render each page as individual image files",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 12px;")
        opt_layout = QHBoxLayout(opt_frame)

        opt_layout.addWidget(QLabel("Image Format:"))
        self.fmt_combo = QComboBox()
        self.fmt_combo.addItems(["PNG (Lossless)", "JPEG (Smaller size)"])
        opt_layout.addWidget(self.fmt_combo)

        opt_layout.addSpacing(20)
        opt_layout.addWidget(QLabel("Resolution (DPI):"))
        self.dpi_combo = QComboBox()
        self.dpi_combo.addItems(["150 DPI (Standard)", "200 DPI (High)", "300 DPI (Print Quality)"])
        self.dpi_combo.setCurrentIndex(1)
        opt_layout.addWidget(self.dpi_combo)

        opt_layout.addStretch()
        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        out_dir = QFileDialog.getExistingDirectory(self, "Select Output Folder for Images")
        if not out_dir:
            return

        fmt = "PNG" if "PNG" in self.fmt_combo.currentText() else "JPEG"
        dpi_str = self.dpi_combo.currentText().split()[0]
        dpi = int(dpi_str)

        self.run_async_task(pdf_to_images, self.selected_file, out_dir, fmt, dpi)


class ImagesToPdfView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Images to PDF",
            subtitle="Combine multiple images (JPG, PNG, WebP, BMP) into a clean, uniform PDF document.",
            icon="📸",
            parent=parent
        )
        self.action_btn.setText("Convert Images to PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop Image files here",
            subtitle="Supports JPG, PNG, WebP, BMP images",
            file_filter="Images (*.png *.jpg *.jpeg *.webp *.bmp)",
            allow_multiple=True
        )
        self.drop_zone.files_selected.connect(self._on_images_added)
        self.content_layout.addWidget(self.drop_zone)

        self.file_list = FileListWidget()
        self.content_layout.addWidget(self.file_list)

        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 12px;")
        opt_layout = QHBoxLayout(opt_frame)

        opt_layout.addWidget(QLabel("Page Size:"))
        self.size_combo = QComboBox()
        self.size_combo.addItems(["Fit to Image", "A4", "Letter"])
        opt_layout.addWidget(self.size_combo)

        opt_layout.addSpacing(20)
        opt_layout.addWidget(QLabel("Orientation:"))
        self.orient_combo = QComboBox()
        self.orient_combo.addItems(["Auto", "Portrait", "Landscape"])
        opt_layout.addWidget(self.orient_combo)

        opt_layout.addStretch()
        self.content_layout.addWidget(opt_frame)

    def _on_images_added(self, paths):
        valid = [p for p in paths if p.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp"))]
        self.file_list.add_files(valid)

    def on_action_clicked(self):
        images = self.file_list.get_files()
        if not images:
            QMessageBox.warning(self, "No Images", "Please add at least one image.")
            return

        default_out = os.path.join(os.path.dirname(images[0]), "images_converted.pdf")
        out_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        page_size = "fit" if "Fit" in self.size_combo.currentText() else self.size_combo.currentText().lower()
        orientation = self.orient_combo.currentText().lower()

        self.run_async_task(images_to_pdf, images, out_path, page_size, orientation)
