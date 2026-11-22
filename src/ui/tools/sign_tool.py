import os
import io
from datetime import date
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QRadioButton, QButtonGroup, QSpinBox, QComboBox,
    QCheckBox, QFileDialog, QMessageBox
)
from PyQt6.QtCore import Qt, QPoint
from PyQt6.QtGui import QPixmap, QImage, QPainter, QPen, QColor, QCursor

from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import get_pdf_page_count
from src.engine.editor import sign_pdf
import pymupdf


class SignaturePadWidget(QLabel):
    """Smooth interactive drawing pad for capturing handwritten signatures."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(380, 140)
        self.setStyleSheet("""
            background: qlineargradient(
                x1:0, y1:0, x2:0, y2:1,
                stop:0 rgba(255, 255, 255, 0.05),
                stop:1 rgba(255, 255, 255, 0.015)
            );
            border: 1px dashed rgba(255, 255, 255, 0.22);
            border-top: 1px dashed rgba(255, 255, 255, 0.35);
            border-radius: 12px;
        """)
        self.last_point = QPoint()
        self.drawing = False
        self.has_content = False
        self.canvas_image = QImage(self.size(), QImage.Format.Format_ARGB32)
        self.canvas_image.fill(Qt.GlobalColor.transparent)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drawing = True
            self.last_point = event.pos()
            self.has_content = True

    def mouseMoveEvent(self, event):
        if self.drawing and event.buttons() & Qt.MouseButton.LeftButton:
            painter = QPainter(self.canvas_image)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            pen = QPen(QColor(255, 255, 255), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
            painter.setPen(pen)
            painter.drawLine(self.last_point, event.pos())
            painter.end()
            self.last_point = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drawing = False

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawImage(0, 0, self.canvas_image)
        if not self.has_content:
            painter.setPen(QColor(161, 161, 170))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "✍️ Sign here with mouse or stylus")
        painter.end()

    def clear(self):
        self.canvas_image.fill(Qt.GlobalColor.transparent)
        self.has_content = False
        self.update()

    def get_png_bytes(self) -> bytes:
        buf = io.BytesIO()
        self.canvas_image.save(buf, "PNG")
        return buf.getvalue()


class SignToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Sign PDF",
            subtitle="Apply your handwritten signature or image stamp with custom date stamping.",
            icon="✒️",
            parent=parent
        )
        self.selected_file = ""
        self.total_pages = 0
        self.uploaded_sig_bytes: bytes = b""
        self.action_btn.setText("Sign && Save PDF")

        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF file to sign",
            subtitle="Select the document you wish to sign",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        self.file_info = QLabel("")
        self.file_info.setProperty("class", "file-info")
        self.content_layout.addWidget(self.file_info)

        # Main Signing Options Frame
        opts_frame = QFrame()
        opts_frame.setProperty("class", "options-panel")
        opts_vbox = QVBoxLayout(opts_frame)
        opts_vbox.setSpacing(14)

        # Signature Type Selection
        sig_header = QHBoxLayout()
        sig_header.addWidget(QLabel("Signature Method:"))
        self.method_group = QButtonGroup(self)

        self.radio_draw = QRadioButton("Draw Handwritten Signature")
        self.radio_draw.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.radio_draw.setChecked(True)
        self.method_group.addButton(self.radio_draw)
        sig_header.addWidget(self.radio_draw)

        self.radio_upload = QRadioButton("Upload Signature Image")
        self.radio_upload.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.method_group.addButton(self.radio_upload)
        sig_header.addWidget(self.radio_upload)
        sig_header.addStretch()
        opts_vbox.addLayout(sig_header)

        # Signature Canvas & Upload Row
        sig_body = QHBoxLayout()
        self.sig_pad = SignaturePadWidget()
        sig_body.addWidget(self.sig_pad)

        sig_btns_vbox = QVBoxLayout()
        sig_btns_vbox.setSpacing(8)

        clear_pad_btn = QPushButton("Clear Signature")
        clear_pad_btn.setProperty("class", "secondary-btn")
        clear_pad_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        clear_pad_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        clear_pad_btn.setFixedWidth(140)
        clear_pad_btn.clicked.connect(self.sig_pad.clear)
        sig_btns_vbox.addWidget(clear_pad_btn)

        self.upload_btn = QPushButton("Choose Image...")
        self.upload_btn.setProperty("class", "secondary-btn")
        self.upload_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.upload_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.upload_btn.setFixedWidth(140)
        self.upload_btn.setEnabled(False)
        self.upload_btn.clicked.connect(self._upload_signature_image)
        sig_btns_vbox.addWidget(self.upload_btn)

        self.upload_status = QLabel("")
        self.upload_status.setStyleSheet("color: #A1A1AA; font-size: 11px;")
        sig_btns_vbox.addWidget(self.upload_status)
        sig_btns_vbox.addStretch()

        sig_body.addLayout(sig_btns_vbox)
        sig_body.addStretch()
        opts_vbox.addLayout(sig_body)

        self.radio_draw.toggled.connect(lambda chk: self.sig_pad.setEnabled(chk))
        self.radio_upload.toggled.connect(lambda chk: self.upload_btn.setEnabled(chk))

        # Position & Page Selection
        pos_row = QHBoxLayout()
        pos_row.addWidget(QLabel("Placement:"))
        self.pos_combo = QComboBox()
        self.pos_combo.addItem("Bottom Right", "bottom_right")
        self.pos_combo.addItem("Bottom Left", "bottom_left")
        self.pos_combo.addItem("Bottom Center", "bottom_center")
        pos_row.addWidget(self.pos_combo)

        pos_row.addSpacing(20)
        pos_row.addWidget(QLabel("Page:"))
        self.page_combo = QComboBox()
        self.page_combo.addItem("Last Page", "last")
        self.page_combo.addItem("First Page", "first")
        pos_row.addWidget(self.page_combo)

        pos_row.addSpacing(20)
        self.date_chk = QCheckBox(f"Include Date Stamp ({date.today().strftime('%Y-%m-%d')})")
        self.date_chk.setChecked(True)
        pos_row.addWidget(self.date_chk)

        pos_row.addStretch()
        opts_vbox.addLayout(pos_row)

        self.content_layout.addWidget(opts_frame)

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            self.total_pages = get_pdf_page_count(self.selected_file)
            base = os.path.basename(self.selected_file)
            self.file_info.setText(f"Ready to sign: {base} ({self.total_pages} pages)")

    def _upload_signature_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Signature Image", "", "Images (*.png *.jpg *.jpeg *.bmp)")
        if file_path:
            with open(file_path, "rb") as f:
                self.uploaded_sig_bytes = f.read()
            self.upload_status.setText(f"Loaded: {os.path.basename(file_path)}")

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        # Determine signature bytes
        if self.radio_draw.isChecked():
            if not self.sig_pad.has_content:
                QMessageBox.warning(self, "No Signature", "Please draw your signature on the pad above.")
                return
            sig_data = self.sig_pad.get_png_bytes()
        else:
            if not self.uploaded_sig_bytes:
                QMessageBox.warning(self, "No Image", "Please upload a signature image file.")
                return
            sig_data = self.uploaded_sig_bytes

        # Determine target page index
        if self.page_combo.currentData() == "last":
            target_page = max(0, self.total_pages - 1)
        else:
            target_page = 0

        # Calculate bounding rect based on page dimensions
        doc = pymupdf.open(self.selected_file)
        page = doc[target_page]
        pw = page.rect.width
        ph = page.rect.height
        doc.close()

        sig_w, sig_h = 160.0, 60.0
        margin = 40.0

        pos_mode = self.pos_combo.currentData()
        if pos_mode == "bottom_right":
            rect = (pw - margin - sig_w, ph - margin - sig_h - 20, pw - margin, ph - margin - 20)
        elif pos_mode == "bottom_left":
            rect = (margin, ph - margin - sig_h - 20, margin + sig_w, ph - margin - 20)
        else:  # bottom_center
            cx = pw / 2.0
            rect = (cx - sig_w / 2.0, ph - margin - sig_h - 20, cx + sig_w / 2.0, ph - margin - 20)

        date_stamp = date.today().strftime("%Y-%m-%d") if self.date_chk.isChecked() else None

        default_out = os.path.splitext(self.selected_file)[0] + "_signed.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Signed PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(sign_pdf, self.selected_file, out_path, sig_data, target_page, rect, date_stamp)
