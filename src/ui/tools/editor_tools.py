import os
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QLineEdit, QComboBox, QDoubleSpinBox, QSpinBox
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.editor import add_watermark, add_page_numbers


class WatermarkToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Watermark PDF",
            subtitle="Stamp a custom text watermark across every page with adjustable angle and opacity.",
            icon="💧",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Apply Watermark")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to watermark",
            subtitle="Stamp copyright, confidential, draft or custom labels",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        # Settings
        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 16px;")
        opt_layout = QVBoxLayout(opt_frame)
        opt_layout.setSpacing(12)

        row1 = QHBoxLayout()
        row1.addWidget(QLabel("Watermark Text:"))
        self.text_input = QLineEdit("CONFIDENTIAL")
        row1.addWidget(self.text_input)
        opt_layout.addLayout(row1)

        row2 = QHBoxLayout()
        row2.addWidget(QLabel("Font Size:"))
        self.size_spin = QSpinBox()
        self.size_spin.setRange(12, 120)
        self.size_spin.setValue(48)
        row2.addWidget(self.size_spin)

        row2.addSpacing(20)
        row2.addWidget(QLabel("Opacity (0.1 - 1.0):"))
        self.opacity_spin = QDoubleSpinBox()
        self.opacity_spin.setRange(0.05, 1.0)
        self.opacity_spin.setSingleStep(0.05)
        self.opacity_spin.setValue(0.25)
        row2.addWidget(self.opacity_spin)

        row2.addSpacing(20)
        row2.addWidget(QLabel("Rotation Angle:"))
        self.rot_combo = QComboBox()
        self.rot_combo.addItems(["45° (Diagonal)", "0° (Horizontal)", "90° (Vertical)", "315° (-45°)"])
        row2.addWidget(self.rot_combo)

        row2.addStretch()
        opt_layout.addLayout(row2)

        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        text = self.text_input.text().strip()
        if not text:
            QMessageBox.warning(self, "No Text", "Please enter watermark text.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_watermarked.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Watermarked PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        rot_deg = 45.0
        if "0°" in self.rot_combo.currentText():
            rot_deg = 0.0
        elif "90°" in self.rot_combo.currentText():
            rot_deg = 90.0
        elif "315°" in self.rot_combo.currentText():
            rot_deg = 315.0

        self.run_async_task(
            add_watermark,
            self.selected_file,
            out_path,
            text=text,
            font_size=float(self.size_spin.value()),
            opacity=float(self.opacity_spin.value()),
            rotation=rot_deg
        )


class PageNumbersToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Page Numbers",
            subtitle="Insert customizable page numbering headers or footers with precise positioning.",
            icon="🔢",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Add Page Numbers")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to add page numbers",
            subtitle="Custom numbering format and position",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        # Settings
        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 16px;")
        opt_layout = QHBoxLayout(opt_frame)

        opt_layout.addWidget(QLabel("Format:"))
        self.fmt_combo = QComboBox()
        self.fmt_combo.addItems([
            "Page {page} of {total}",
            "{page} / {total}",
            "Page {page}",
            "{page}"
        ])
        opt_layout.addWidget(self.fmt_combo)

        opt_layout.addSpacing(16)
        opt_layout.addWidget(QLabel("Position:"))
        self.pos_combo = QComboBox()
        self.pos_combo.addItems([
            "Bottom Center",
            "Bottom Right",
            "Bottom Left",
            "Top Center",
            "Top Right",
            "Top Left"
        ])
        opt_layout.addWidget(self.pos_combo)

        opt_layout.addSpacing(16)
        opt_layout.addWidget(QLabel("Start Page #:"))
        self.start_spin = QSpinBox()
        self.start_spin.setRange(1, 10000)
        self.start_spin.setValue(1)
        opt_layout.addWidget(self.start_spin)

        opt_layout.addStretch()
        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_numbered.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Numbered PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        pos = self.pos_combo.currentText().lower().replace(" ", "-")
        fmt = self.fmt_combo.currentText()
        start = self.start_spin.value()

        self.run_async_task(
            add_page_numbers,
            self.selected_file,
            out_path,
            format_pattern=fmt,
            position=pos,
            start_number=start
        )
