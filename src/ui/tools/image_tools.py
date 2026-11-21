import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QHBoxLayout, QVBoxLayout, QLabel, QFrame, QComboBox
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.ui.components.file_list import FileListWidget
from src.engine.converter import pdf_to_images, images_to_pdf, extract_images_from_pdf


class PdfToImagesView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="PDF to Images",
            subtitle="Convert PDF pages to high-resolution images or extract original embedded images.",
            icon="🖼️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Convert to Images")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to extract/convert images",
            subtitle="Render pages as images or extract raw photos",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        opt_frame = QFrame()
        opt_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        opt_vbox = QVBoxLayout(opt_frame)
        opt_vbox.setSpacing(12)

        # Mode row
        mode_row = QHBoxLayout()
        mode_lbl = QLabel("Extraction Mode:")
        mode_lbl.setStyleSheet("color: #F8FAFC; font-weight: 600;")
        mode_row.addWidget(mode_lbl)

        self.mode_combo = QComboBox()
        self.mode_combo.addItem("Convert Entire Pages to Images", "render_pages")
        self.mode_combo.addItem("Extract Embedded Images Only (Raw photos & graphics)", "extract_embedded")
        self.mode_combo.currentIndexChanged.connect(self._on_mode_changed)
        mode_row.addWidget(self.mode_combo)
        mode_row.addStretch()
        opt_vbox.addLayout(mode_row)

        # Render options row
        self.render_opts_row = QHBoxLayout()
        self.render_opts_row.addWidget(QLabel("Image Format:"))
        self.fmt_combo = QComboBox()
        self.fmt_combo.addItems(["PNG (Lossless)", "JPEG (Smaller size)"])
        self.render_opts_row.addWidget(self.fmt_combo)

        self.render_opts_row.addSpacing(20)
        self.render_opts_row.addWidget(QLabel("Resolution (DPI):"))
        self.dpi_combo = QComboBox()
        self.dpi_combo.addItems(["150 DPI (Standard)", "200 DPI (High)", "300 DPI (Print Quality)"])
        self.dpi_combo.setCurrentIndex(1)
        self.render_opts_row.addWidget(self.dpi_combo)

        self.render_opts_row.addStretch()
        opt_vbox.addLayout(self.render_opts_row)

        self.content_layout.addWidget(opt_frame)

    def _on_mode_changed(self, idx):
        is_render = (self.mode_combo.currentData() == "render_pages")
        self.fmt_combo.setEnabled(is_render)
        self.dpi_combo.setEnabled(is_render)
        if is_render:
            self.action_btn.setText("Convert Pages to Images")
        else:
            self.action_btn.setText("Extract Embedded Images")

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Loaded: {base}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        out_dir = QFileDialog.getExistingDirectory(self, "Select Output Folder for Images")
        if not out_dir:
            return

        mode = self.mode_combo.currentData()
        if mode == "extract_embedded":
            self.run_async_task(extract_images_from_pdf, self.selected_file, out_dir)
        else:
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
        opt_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 12px;
            }
        """)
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
