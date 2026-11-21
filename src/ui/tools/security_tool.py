import os
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QMessageBox, QFileDialog, QHBoxLayout, QVBoxLayout,
    QLabel, QFrame, QLineEdit, QCheckBox
)
from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.security import protect_pdf, unlock_pdf, is_pdf_encrypted


class ProtectToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Protect PDF",
            subtitle="Encrypt your PDF document with AES-256 standard and set access permissions.",
            icon="🔒",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Protect PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to protect",
            subtitle="Add military-grade AES-256 encryption",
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
        row1.addWidget(QLabel("Set Password:"))
        self.pw_input = QLineEdit()
        self.pw_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.pw_input.setPlaceholderText("Enter a strong password")
        row1.addWidget(self.pw_input)

        row1.addSpacing(16)
        row1.addWidget(QLabel("Confirm:"))
        self.pw_confirm = QLineEdit()
        self.pw_confirm.setEchoMode(QLineEdit.EchoMode.Password)
        self.pw_confirm.setPlaceholderText("Re-type password")
        row1.addWidget(self.pw_confirm)
        opt_layout.addLayout(row1)

        row2 = QHBoxLayout()
        self.chk_print = QCheckBox("Allow Printing")
        self.chk_print.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.chk_print.setChecked(True)
        row2.addWidget(self.chk_print)

        self.chk_copy = QCheckBox("Allow Copying Text/Images")
        self.chk_copy.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.chk_copy.setChecked(True)
        row2.addWidget(self.chk_copy)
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

        pw = self.pw_input.text()
        conf = self.pw_confirm.text()
        if not pw:
            QMessageBox.warning(self, "Empty Password", "Please enter a password.")
            return
        if pw != conf:
            QMessageBox.warning(self, "Mismatch", "Passwords do not match.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_protected.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Protected PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(
            protect_pdf,
            self.selected_file,
            out_path,
            user_password=pw,
            allow_printing=self.chk_print.isChecked(),
            allow_copying=self.chk_copy.isChecked()
        )


class UnlockToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Unlock PDF",
            subtitle="Remove password security and editing restrictions from an encrypted PDF.",
            icon="🔓",
            parent=parent
        )
        self.selected_file = ""
        self.action_btn.setText("Unlock & Decrypt PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop locked PDF file here",
            subtitle="Enter the document password to strip encryption",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        # Settings
        opt_frame = QFrame()
        opt_frame.setStyleSheet("background-color: #1E293B; border-radius: 8px; padding: 16px;")
        opt_layout = QHBoxLayout(opt_frame)

        opt_layout.addWidget(QLabel("Document Password:"))
        self.pw_input = QLineEdit()
        self.pw_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.pw_input.setPlaceholderText("Enter current password to unlock")
        opt_layout.addWidget(self.pw_input)

        opt_layout.addStretch()
        self.content_layout.addWidget(opt_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            if is_pdf_encrypted(self.selected_file):
                self.drop_zone.title_label.setText(f"Locked File: {os.path.basename(self.selected_file)}")
            else:
                self.drop_zone.title_label.setText(f"File: {os.path.basename(self.selected_file)} (Not password protected)")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        pw = self.pw_input.text()
        default_out = os.path.splitext(self.selected_file)[0] + "_unlocked.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Unlocked PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(unlock_pdf, self.selected_file, out_path, pw)
