import os
from typing import Optional, Callable
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QProgressBar, QMessageBox, QFileDialog
)
from PyQt6.QtCore import Qt, pyqtSignal, QUrl
from PyQt6.QtGui import QCursor, QDesktopServices
from src.ui.components.worker import TaskWorker


class BaseToolView(QWidget):
    back_to_home = pyqtSignal()

    def __init__(self, title: str, subtitle: str, icon: str = "📄", parent=None):
        super().__init__(parent)
        self.title = title
        self.subtitle = subtitle
        self.icon = icon
        self.worker: Optional[TaskWorker] = None
        self.last_output_path = ""

        # Main layout
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 24, 30, 24)
        self.main_layout.setSpacing(16)

        self._build_header()

        # Content area for child tools to populate
        self.content_layout = QVBoxLayout()
        self.content_layout.setSpacing(16)
        self.main_layout.addLayout(self.content_layout)

        # Progress and Action Footer
        self._build_footer()

    def _build_header(self):
        header_bar = QHBoxLayout()

        back_btn = QPushButton("← Back to Tools")
        back_btn.setObjectName("SecondaryBtn")
        back_btn.setProperty("class", "secondary-btn")
        back_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        back_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        back_btn.setFixedWidth(130)
        back_btn.clicked.connect(self.back_to_home.emit)
        header_bar.addWidget(back_btn)

        header_bar.addSpacing(16)

        title_layout = QVBoxLayout()
        title_row = QHBoxLayout()
        icon_lbl = QLabel(self.icon)
        icon_lbl.setStyleSheet("font-size: 24px; background: transparent;")
        title_row.addWidget(icon_lbl)

        title_lbl = QLabel(self.title)
        title_lbl.setProperty("class", "page-title")
        title_row.addWidget(title_lbl)
        title_row.addStretch()
        title_layout.addLayout(title_row)

        sub_lbl = QLabel(self.subtitle)
        sub_lbl.setProperty("class", "text-muted")
        title_layout.addWidget(sub_lbl)

        header_bar.addLayout(title_layout)
        header_bar.addStretch()
        self.main_layout.addLayout(header_bar)

    def _build_footer(self):
        # Progress section
        self.progress_container = QWidget()
        prog_layout = QVBoxLayout(self.progress_container)
        prog_layout.setContentsMargins(0, 0, 0, 0)
        prog_layout.setSpacing(4)

        self.status_label = QLabel("")
        self.status_label.setProperty("class", "text-muted")
        prog_layout.addWidget(self.status_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        prog_layout.addWidget(self.progress_bar)

        self.progress_container.setVisible(False)
        self.main_layout.addWidget(self.progress_container)

        # Action Buttons row
        action_row = QHBoxLayout()
        action_row.addStretch()

        self.action_btn = QPushButton(f"Execute {self.title}")
        self.action_btn.setObjectName("PrimaryBtn")
        self.action_btn.setProperty("class", "primary-btn")
        self.action_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.action_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.action_btn.setFixedHeight(42)
        self.action_btn.setMinimumWidth(180)
        self.action_btn.clicked.connect(self.on_action_clicked)
        action_row.addWidget(self.action_btn)

        self.main_layout.addLayout(action_row)

    def on_action_clicked(self):
        """Override in subclasses to trigger operation."""
        pass

    def run_async_task(self, target_fn: Callable, *args, **kwargs):
        """Execute a task in a background QThread to keep UI interactive."""
        self.action_btn.setEnabled(False)
        self.progress_container.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("Starting task...")

        self.worker = TaskWorker(target_fn, *args, **kwargs)
        self.worker.progress_updated.connect(self._on_progress)
        self.worker.task_finished.connect(self._on_task_finished)
        self.worker.start()

    def _on_progress(self, current: int, total: int, message: str):
        if total > 0:
            pct = int((current / total) * 100)
            self.progress_bar.setValue(pct)
        self.status_label.setText(message)

    def _on_task_finished(self, success: bool, result: object, error_msg: str):
        self.action_btn.setEnabled(True)
        if success:
            self.progress_bar.setValue(100)
            self.status_label.setText("Completed successfully!")
            if isinstance(result, (list, tuple)) and result:
                self.last_output_path = str(result[0])
            else:
                self.last_output_path = str(result)
            self._show_success_dialog(result)
        else:
            self.progress_bar.setValue(0)
            self.status_label.setText("Failed!")
            QMessageBox.critical(self, "Error", f"An error occurred:\n{error_msg}")

    def _show_success_dialog(self, result: object):
        msg = QMessageBox(self)
        msg.setWindowTitle("Success!")
        
        is_multi = isinstance(result, (list, tuple))
        if is_multi:
            file_count = len(result)
            sample_path = str(result[0]) if file_count > 0 else ""
            folder = os.path.dirname(os.path.abspath(sample_path)) if sample_path else ""
            msg.setText(f"{file_count} files processed successfully!\n\nSaved to directory:\n{folder}")
            target_file = sample_path
            target_folder = folder
        else:
            path_str = str(result)
            msg.setText(f"File processed successfully!\n\nSaved to:\n{path_str}")
            target_file = path_str
            target_folder = os.path.dirname(os.path.abspath(path_str)) if os.path.isfile(path_str) else path_str

        msg.setIcon(QMessageBox.Icon.Information)

        open_btn = msg.addButton("Open File", QMessageBox.ButtonRole.ActionRole)
        folder_btn = msg.addButton("Open Folder", QMessageBox.ButtonRole.ActionRole)
        msg.addButton("Done", QMessageBox.ButtonRole.RejectRole)

        msg.exec()

        clicked = msg.clickedButton()
        if clicked == open_btn:
            self._open_file(target_file)
        elif clicked == folder_btn:
            self._open_folder(target_folder)

    SAFE_EXTENSIONS = {
        ".pdf", ".docx", ".xlsx", ".pptx", ".png",
        ".jpg", ".jpeg", ".webp", ".bmp", ".txt"
    }

    def _open_file(self, path: str):
        try:
            if isinstance(path, (list, tuple)):
                path = str(path[0]) if path else ""

            if not path or not os.path.exists(path):
                QMessageBox.warning(self, "Not Found", f"File does not exist: {path}")
                return

            ext = os.path.splitext(path)[1].lower()
            if ext not in self.SAFE_EXTENSIONS:
                QMessageBox.warning(self, "Security Restriction", f"Opening files with extension '{ext}' is prohibited for security.")
                return

            # Open via sandboxed desktop service
            QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.abspath(path)))
        except Exception as e:
            QMessageBox.warning(self, "Could not open", str(e))

    def _open_folder(self, path: str):
        try:
            if isinstance(path, (list, tuple)):
                path = os.path.dirname(os.path.abspath(path[0])) if path else ""

            folder = os.path.dirname(os.path.abspath(path)) if os.path.isfile(path) else os.path.abspath(path)
            if not folder or not os.path.isdir(folder):
                QMessageBox.warning(self, "Not Found", f"Directory does not exist: {folder}")
                return

            # Open directory via Qt desktop service safely
            QDesktopServices.openUrl(QUrl.fromLocalFile(folder))
        except Exception as e:
            QMessageBox.warning(self, "Could not open folder", str(e))
