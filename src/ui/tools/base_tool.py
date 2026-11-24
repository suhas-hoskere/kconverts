import os
from typing import Optional, Callable
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QProgressBar, QMessageBox, QFileDialog, QFrame, QScrollArea, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal, QUrl
from PyQt6.QtGui import QCursor, QDesktopServices
from src.ui.components.worker import TaskWorker
from src.ui.components.glass_button import GlassButton


class BaseToolView(QWidget):
    back_to_home = pyqtSignal()

    def __init__(self, title: str, subtitle: str, icon: str = "📄", parent=None):
        super().__init__(parent)
        self.title = title
        self.subtitle = subtitle
        self.icon = icon
        self.worker: Optional[TaskWorker] = None
        self.last_output_path = ""

        # Root layout with centered studio workspace and scroll area
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.verticalScrollBar().setSingleStep(30)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        outer_widget = QWidget()
        outer_layout = QHBoxLayout(outer_widget)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        outer_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)

        studio_container = QWidget()
        studio_container.setMaximumWidth(1040)
        studio_container.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        self.main_layout = QVBoxLayout(studio_container)
        self.main_layout.setContentsMargins(28, 20, 28, 28)
        self.main_layout.setSpacing(16)

        self._build_header()

        # Content area for child tools to populate
        self.content_layout = QVBoxLayout()
        self.content_layout.setSpacing(16)
        self.main_layout.addLayout(self.content_layout)

        # Progress and Action Footer
        self._build_footer()

        # Bottom stretch to keep controls compactly unified and eliminate empty vertical voids
        self.main_layout.addStretch(1)

        outer_layout.addWidget(studio_container)
        scroll.setWidget(outer_widget)
        root_layout.addWidget(scroll)

    def _build_header(self):
        # 1. Top navigation breadcrumb bar
        nav_bar = QHBoxLayout()
        nav_bar.setContentsMargins(0, 0, 0, 0)
        nav_bar.setSpacing(12)

        back_btn = GlassButton("←  Back to Tools")
        back_btn.setObjectName("SecondaryBtn")
        back_btn.setProperty("class", "secondary-btn")
        back_btn.setFixedHeight(34)
        back_btn.setFixedWidth(140)
        back_btn.clicked.connect(self.back_to_home.emit)
        nav_bar.addWidget(back_btn)

        crumb_sep = QLabel("›")
        crumb_sep.setStyleSheet("color: rgba(255, 255, 255, 0.35); font-size: 16px; font-weight: bold; background: transparent;")
        nav_bar.addWidget(crumb_sep)

        crumb_title = QLabel(self.title)
        crumb_title.setStyleSheet("color: #D4D4D8; font-size: 13px; font-weight: 600; background: transparent;")
        nav_bar.addWidget(crumb_title)

        nav_bar.addStretch()
        self.main_layout.addLayout(nav_bar)

        # 2. Prominent Tool Identity Banner
        banner = QFrame()
        banner.setObjectName("ToolHeaderBanner")
        banner.setStyleSheet("""
            QFrame#ToolHeaderBanner {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 255, 255, 0.06),
                    stop:0.4 rgba(255, 255, 255, 0.025),
                    stop:1 rgba(255, 255, 255, 0.008)
                );
                border: 1px solid rgba(255, 255, 255, 0.10);
                border-top: 1px solid rgba(255, 255, 255, 0.24);
                border-left: 1px solid rgba(255, 255, 255, 0.16);
                border-radius: 16px;
            }
        """)
        b_layout = QVBoxLayout(banner)
        b_layout.setContentsMargins(22, 16, 22, 16)
        b_layout.setSpacing(6)

        title_row = QHBoxLayout()
        title_row.setSpacing(14)
        title_row.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        icon_tile = QFrame()
        icon_tile.setObjectName("ToolIconTile")
        icon_tile.setFixedSize(44, 44)
        it_layout = QVBoxLayout(icon_tile)
        it_layout.setContentsMargins(0, 0, 0, 0)
        it_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon_box = QLabel(self.icon)
        icon_box.setStyleSheet("font-size: 22px; background: transparent;")
        icon_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
        it_layout.addWidget(icon_box)
        title_row.addWidget(icon_tile)

        title_vbox = QVBoxLayout()
        title_vbox.setSpacing(2)
        title_vbox.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        t_lbl = QLabel(self.title)
        t_lbl.setStyleSheet("font-size: 20px; font-weight: 800; color: #FFFFFF; background: transparent;")
        title_vbox.addWidget(t_lbl)

        s_lbl = QLabel(self.subtitle)
        s_lbl.setStyleSheet("font-size: 13px; color: #A1A1AA; background: transparent;")
        title_vbox.addWidget(s_lbl)

        title_row.addLayout(title_vbox)
        title_row.addStretch()
        b_layout.addLayout(title_row)

        self.main_layout.addWidget(banner)

    def _build_footer(self):
        # Progress section
        self.progress_container = QWidget()
        prog_layout = QVBoxLayout(self.progress_container)
        prog_layout.setContentsMargins(0, 0, 0, 0)
        prog_layout.setSpacing(6)

        self.status_label = QLabel("")
        self.status_label.setStyleSheet("font-size: 13px; font-weight: 600; color: #FFFFFF; background: transparent;")
        prog_layout.addWidget(self.status_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        self.progress_bar.setFixedHeight(12)
        prog_layout.addWidget(self.progress_bar)

        self.progress_container.setVisible(False)
        self.main_layout.addWidget(self.progress_container)

        # Action Buttons row
        action_row = QHBoxLayout()
        action_row.addStretch()

        self.action_btn = GlassButton(f"Execute {self.title}")
        self.action_btn.setObjectName("PrimaryBtn")
        self.action_btn.setProperty("class", "primary-btn")
        self.action_btn.setFixedHeight(44)
        self.action_btn.setMinimumWidth(200)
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
