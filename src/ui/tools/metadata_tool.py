import os
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QLabel, QFrame, QVBoxLayout,
    QHBoxLayout, QLineEdit, QFormLayout, QPushButton
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.editor import get_pdf_metadata, set_pdf_metadata


class MetadataToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Edit PDF Metadata",
            subtitle="View, modify, or strip document properties, author details, and keywords.",
            icon="🏷️",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Save PDF with Updated Metadata")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF to view and edit metadata",
            subtitle="Select a PDF to inspect its document properties",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setStyleSheet("color: #38BDF8; font-weight: 600; padding: 4px 0;")
        self.content_layout.addWidget(self.file_info)

        # Metadata Form Frame
        form_frame = QFrame()
        form_frame.setStyleSheet("""
            QFrame {
                background-color: #1E293B;
                border: 1px solid #334155;
                border-radius: 12px;
                padding: 16px;
            }
        """)
        form_vbox = QVBoxLayout(form_frame)
        form_layout = QFormLayout()
        form_layout.setSpacing(12)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Document title")
        form_layout.addRow("Title:", self.title_input)

        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("Author name")
        form_layout.addRow("Author:", self.author_input)

        self.subject_input = QLineEdit()
        self.subject_input.setPlaceholderText("Subject or description")
        form_layout.addRow("Subject:", self.subject_input)

        self.keywords_input = QLineEdit()
        self.keywords_input.setPlaceholderText("Comma-separated keywords (e.g. invoice, report, 2026)")
        form_layout.addRow("Keywords:", self.keywords_input)

        self.creator_input = QLineEdit()
        self.creator_input.setPlaceholderText("Application or creator")
        form_layout.addRow("Creator:", self.creator_input)

        form_vbox.addLayout(form_layout)

        # Clear button row
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        clear_btn = QPushButton("Clear All Metadata")
        clear_btn.setProperty("class", "secondary-btn")
        clear_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        clear_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        clear_btn.setFixedWidth(160)
        clear_btn.clicked.connect(self._clear_fields)
        btn_row.addWidget(clear_btn)
        form_vbox.addLayout(btn_row)

        self.content_layout.addWidget(form_frame)

    def _clear_fields(self):
        self.title_input.clear()
        self.author_input.clear()
        self.subject_input.clear()
        self.keywords_input.clear()
        self.creator_input.clear()

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Loaded: {base}")
            try:
                meta = get_pdf_metadata(self.selected_file)
                self.title_input.setText(meta.get("title", "") or "")
                self.author_input.setText(meta.get("author", "") or "")
                self.subject_input.setText(meta.get("subject", "") or "")
                self.keywords_input.setText(meta.get("keywords", "") or "")
                self.creator_input.setText(meta.get("creator", "") or "")
            except Exception as e:
                self.file_info.setText(f"Error loading metadata: {e}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        new_meta = {
            "title": self.title_input.text().strip(),
            "author": self.author_input.text().strip(),
            "subject": self.subject_input.text().strip(),
            "keywords": self.keywords_input.text().strip(),
            "creator": self.creator_input.text().strip()
        }

        default_out = os.path.splitext(self.selected_file)[0] + "_metadata.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(set_pdf_metadata, self.selected_file, out_path, new_meta)
