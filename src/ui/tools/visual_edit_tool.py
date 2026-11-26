import os
from typing import Dict, List, Optional
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QLineEdit, QSpinBox, QComboBox,
    QColorDialog, QFileDialog, QMessageBox, QInputDialog, QListWidget
)
from PyQt6.QtCore import Qt, QPoint, QRect, pyqtSignal
from PyQt6.QtGui import QPixmap, QImage, QPainter, QColor, QPen, QBrush, QCursor

from src.ui.tools.base_tool import BaseToolView
from src.ui.components.drop_zone import DropZoneWidget
from src.engine.organizer import get_pdf_page_count, render_page_thumbnail
from src.engine.editor import apply_page_annotations
import pymupdf


class InteractivePageCanvas(QLabel):
    """Interactive canvas that displays the PDF page and captures click/drag annotations."""
    clicked_point = pyqtSignal(float, float)  # Normalized (0..1) or PDF point coords

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("background-color: rgba(255, 255, 255, 0.02); border: 2px dashed rgba(255, 255, 255, 0.15); border-radius: 10px;")
        self.setMinimumSize(400, 500)
        self.current_pixmap: Optional[QPixmap] = None
        self.page_width_pt: float = 595.0
        self.page_height_pt: float = 842.0
        self.annotations: List[dict] = []

    def set_page_image(self, png_bytes: bytes, width_pt: float, height_pt: float, annots: List[dict]):
        self.page_width_pt = width_pt
        self.page_height_pt = height_pt
        self.annotations = annots

        qimg = QImage.fromData(png_bytes)
        self.current_pixmap = QPixmap.fromImage(qimg)
        self.update_canvas()

    def update_canvas(self):
        if not self.current_pixmap:
            return

        # Paint annotations onto pixmap copy for live preview
        canvas_copy = self.current_pixmap.copy()
        painter = QPainter(canvas_copy)
        pw = canvas_copy.width()
        ph = canvas_copy.height()

        scale_x = pw / max(1.0, self.page_width_pt)
        scale_y = ph / max(1.0, self.page_height_pt)

        for item in self.annotations:
            kind = item.get("type", "text")
            if kind == "text":
                x = int(item["x"] * scale_x)
                y = int(item["y"] * scale_y)
                text = item.get("text", "")
                font = painter.font()
                font.setPointSize(max(10, int(item.get("fontsize", 14) * scale_x * 0.8)))
                font.setBold(True)
                painter.setFont(font)
                c = item.get("color", (0.0, 0.0, 0.0))
                painter.setPen(QColor(int(c[0]*255), int(c[1]*255), int(c[2]*255)))
                painter.drawText(x, y, text)

            elif kind in ("redaction", "highlight"):
                x0 = int(item["x0"] * scale_x)
                y0 = int(item["y0"] * scale_y)
                x1 = int(item["x1"] * scale_x)
                y1 = int(item["y1"] * scale_y)
                w = max(4, x1 - x0)
                h = max(4, y1 - y0)
                if kind == "redaction":
                    c = item.get("color", (0.0, 0.0, 0.0))
                    painter.setBrush(QBrush(QColor(int(c[0]*255), int(c[1]*255), int(c[2]*255))))
                    painter.setPen(Qt.PenStyle.NoPen)
                    painter.drawRect(x0, y0, w, h)
                else:  # highlight
                    painter.setBrush(QBrush(QColor(255, 235, 59, 100)))
                    painter.setPen(Qt.PenStyle.NoPen)
                    painter.drawRect(x0, y0, w, h)

            elif kind == "image":
                x0 = int(item["x0"] * scale_x)
                y0 = int(item["y0"] * scale_y)
                x1 = int(item["x1"] * scale_x)
                y1 = int(item["y1"] * scale_y)
                w = max(4, x1 - x0)
                h = max(4, y1 - y0)
                img_bytes = item.get("image_bytes")
                if img_bytes:
                    stamp = QPixmap()
                    stamp.loadFromData(img_bytes)
                    painter.drawPixmap(x0, y0, w, h, stamp)

        painter.end()
        self.setPixmap(canvas_copy)

    def mousePressEvent(self, event):
        if not self.current_pixmap or self.current_pixmap.isNull():
            return
        # Calculate coordinate on the PDF page in points
        pos = event.pos()
        # Offset within QLabel if centered
        lbl_w = self.width()
        lbl_h = self.height()
        pm_w = self.current_pixmap.width()
        pm_h = self.current_pixmap.height()

        offset_x = (lbl_w - pm_w) / 2.0
        offset_y = (lbl_h - pm_h) / 2.0

        rel_x = pos.x() - offset_x
        rel_y = pos.y() - offset_y

        if 0 <= rel_x <= pm_w and 0 <= rel_y <= pm_h:
            pt_x = (rel_x / pm_w) * self.page_width_pt
            pt_y = (rel_y / pm_h) * self.page_height_pt
            self.clicked_point.emit(pt_x, pt_y)


class EditPdfToolView(BaseToolView):
    def __init__(self, parent=None):
        super().__init__(
            title="Edit PDF",
            subtitle="Visually add text boxes, whiteout, blackout redaction, highlights, and images to any page.",
            icon="✏️",
            parent=parent
        )
        self.selected_file = ""
        self.current_page_idx = 0
        self.total_pages = 0
        self.annotations_by_page: Dict[int, List[dict]] = {}
        self.current_pdf_doc = None
        self.action_btn.setText("Save Edited PDF")

        # Top dropzone when no file loaded
        self.drop_zone = DropZoneWidget(
            title="Drag & Drop PDF to start editing pages",
            subtitle="Interactive visual editor for text, shapes, redaction and stamps",
            allow_multiple=False
        )
        self.drop_zone.files_selected.connect(self._on_file_selected)
        self.content_layout.addWidget(self.drop_zone)

        # Editor Main Area (visible once file is loaded)
        self.editor_container = QWidget()
        editor_layout = QVBoxLayout(self.editor_container)
        editor_layout.setContentsMargins(0, 0, 0, 0)
        editor_layout.setSpacing(10)

        # 1. Navigation & Mode Toolbar
        toolbar = QFrame()
        toolbar.setProperty("class", "options-panel")
        tb_layout = QHBoxLayout(toolbar)
        tb_layout.setSpacing(8)

        self.prev_btn = QPushButton("◄ Prev")
        self.prev_btn.setProperty("class", "secondary-btn")
        self.prev_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.prev_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.prev_btn.setFixedWidth(75)
        self.prev_btn.clicked.connect(self._prev_page)
        tb_layout.addWidget(self.prev_btn)

        self.page_lbl = QLabel("Page 1 / 1")
        self.page_lbl.setStyleSheet("color: #FFFFFF; font-weight: 700; font-size: 13px; background: transparent;")
        tb_layout.addWidget(self.page_lbl)

        self.next_btn = QPushButton("Next ►")
        self.next_btn.setProperty("class", "secondary-btn")
        self.next_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.next_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.next_btn.setFixedWidth(75)
        self.next_btn.clicked.connect(self._next_page)
        tb_layout.addWidget(self.next_btn)

        tb_layout.addSpacing(16)

        # Mode Selector
        tb_layout.addWidget(QLabel("Tool:"))
        self.tool_combo = QComboBox()
        self.tool_combo.addItem("📝 Add Text Box", "text")
        self.tool_combo.addItem("⬛ Blackout Redaction", "redaction_black")
        self.tool_combo.addItem("⬜ Whiteout Box", "redaction_white")
        self.tool_combo.addItem("🖍️ Highlighter", "highlight")
        self.tool_combo.addItem("🖼️ Insert Image / Stamp", "image")
        self.tool_combo.currentIndexChanged.connect(self._on_tool_changed)
        tb_layout.addWidget(self.tool_combo)

        # Text input field
        self.text_input = QLineEdit()
        self.text_input.setPlaceholderText("New text...")
        self.text_input.setFixedWidth(140)
        tb_layout.addWidget(self.text_input)

        find_replace_btn = QPushButton("🔍 Replace All")
        find_replace_btn.setProperty("class", "secondary-btn")
        find_replace_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        find_replace_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        find_replace_btn.setFixedWidth(105)
        find_replace_btn.clicked.connect(self._open_find_replace_dialog)
        tb_layout.addWidget(find_replace_btn)

        tb_layout.addStretch()

        undo_btn = QPushButton("↩ Undo")
        undo_btn.setProperty("class", "secondary-btn")
        undo_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        undo_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        undo_btn.setFixedWidth(75)
        undo_btn.clicked.connect(self._undo_last_annotation)
        tb_layout.addWidget(undo_btn)

        clear_btn = QPushButton("🗑 Clear Page")
        clear_btn.setObjectName("DangerBtn")
        clear_btn.setProperty("class", "danger-btn")
        clear_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        clear_btn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        clear_btn.setFixedWidth(110)
        clear_btn.clicked.connect(self._clear_page_annotations)
        tb_layout.addWidget(clear_btn)

        editor_layout.addWidget(toolbar)

        # 2. Main Canvas Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background-color: #000000; border: 1px solid rgba(255, 255, 255, 0.08); border-radius: 10px;")

        self.canvas = InteractivePageCanvas()
        self.canvas.clicked_point.connect(self._on_canvas_clicked)
        scroll.setWidget(self.canvas)
        editor_layout.addWidget(scroll, stretch=1)

        self.editor_container.setVisible(False)
        self.content_layout.addWidget(self.editor_container, stretch=1)

    def _on_tool_changed(self):
        tool = self.tool_combo.currentData()
        self.text_input.setVisible(tool == "text")

    def _on_file_selected(self, paths):
        if paths and paths[0].lower().endswith(".pdf"):
            self.selected_file = paths[0]
            self.total_pages = get_pdf_page_count(self.selected_file)
            self.current_page_idx = 0
            self.annotations_by_page = {i: [] for i in range(self.total_pages)}
            self.drop_zone.setVisible(False)
            self.editor_container.setVisible(True)
            self._render_current_page()

    def _render_current_page(self):
        if not self.selected_file or self.total_pages == 0:
            return

        self.page_lbl.setText(f"Page {self.current_page_idx + 1} / {self.total_pages}")
        self.prev_btn.setEnabled(self.current_page_idx > 0)
        self.next_btn.setEnabled(self.current_page_idx < self.total_pages - 1)

        # Get page dimensions
        doc = pymupdf.open(self.selected_file)
        page = doc[self.current_page_idx]
        w_pt = page.rect.width
        h_pt = page.rect.height
        doc.close()

        png_bytes = render_page_thumbnail(self.selected_file, self.current_page_idx, dpi=120)
        annots = self.annotations_by_page.get(self.current_page_idx, [])
        self.canvas.set_page_image(png_bytes, w_pt, h_pt, annots)

    def _prev_page(self):
        if self.current_page_idx > 0:
            self.current_page_idx -= 1
            self._render_current_page()

    def _next_page(self):
        if self.current_page_idx < self.total_pages - 1:
            self.current_page_idx += 1
            self._render_current_page()

    def _open_find_replace_dialog(self):
        if not self.selected_file:
            QMessageBox.information(self, "No Document", "Please load a PDF document first.")
            return

        find_str, ok1 = QInputDialog.getText(self, "Find & Replace", "Enter text to find in document:")
        if not ok1 or not find_str:
            return

        replace_str, ok2 = QInputDialog.getText(self, "Find & Replace", f"Replace all occurrences of '{find_str}' with:")
        if not ok2:
            return

        from src.engine.editor import find_and_replace_text
        import tempfile
        out_temp = os.path.join(tempfile.gettempdir(), f"replaced_{os.path.basename(self.selected_file)}")
        count = find_and_replace_text(self.selected_file, out_temp, find_str, replace_str)

        if count > 0:
            self.selected_file = out_temp
            self.annotations_by_page = {i: [] for i in range(self.total_pages)}
            self._render_current_page()
            QMessageBox.information(self, "Replaced", f"Successfully replaced {count} occurrence(s) across document.")
        else:
            QMessageBox.information(self, "Not Found", f"No occurrences of '{find_str}' were found.")

    def _on_canvas_clicked(self, x: float, y: float):
        tool = self.tool_combo.currentData()
        page_annots = self.annotations_by_page.setdefault(self.current_page_idx, [])

        if tool == "text":
            # Check if user clicked on existing text in the document
            existing_word = ""
            word_rect = None
            try:
                doc = pymupdf.open(self.selected_file)
                page = doc[self.current_page_idx]
                words = page.get_text("words")
                doc.close()
                for w in words:
                    # w: (x0, y0, x1, y1, "word", block, line, word_no)
                    if (w[0] - 6 <= x <= w[2] + 6) and (w[1] - 4 <= y <= w[3] + 4):
                        existing_word = w[4]
                        word_rect = (w[0], w[1], w[2], w[3])
                        break
            except Exception:
                pass

            if existing_word and word_rect:
                txt, ok = QInputDialog.getText(
                    self,
                    "Edit Existing Text",
                    f"Replace original text '{existing_word}' with:",
                    text=existing_word
                )
                if not ok:
                    return

                # Erase the underlying text with clean whiteout redaction so old text never bleeds through
                page_annots.append({
                    "type": "redaction",
                    "x0": word_rect[0] - 1,
                    "y0": word_rect[1] - 1,
                    "x1": word_rect[2] + 1,
                    "y1": word_rect[3] + 1,
                    "color": (1.0, 1.0, 1.0)
                })
                # Insert replacement text at exact baseline
                if txt.strip():
                    page_annots.append({
                        "type": "text",
                        "x": word_rect[0],
                        "y": word_rect[3],
                        "text": txt,
                        "fontsize": max(10.0, word_rect[3] - word_rect[1]),
                        "color": (0.0, 0.0, 0.0)
                    })
            else:
                txt = self.text_input.text().strip()
                if not txt:
                    txt, ok = QInputDialog.getText(self, "Add Text", "Enter text to place at this location:")
                    if not ok or not txt:
                        return

                page_annots.append({
                    "type": "text",
                    "x": x,
                    "y": y,
                    "text": txt,
                    "fontsize": 14.0,
                    "color": (0.1, 0.1, 0.1)
                })

        elif tool == "redaction_black":
            # Place standard redaction box centered around click
            page_annots.append({
                "type": "redaction",
                "x0": max(0, x - 60),
                "y0": max(0, y - 10),
                "x1": x + 60,
                "y1": y + 10,
                "color": (0.0, 0.0, 0.0)
            })

        elif tool == "redaction_white":
            # Place whiteout box
            page_annots.append({
                "type": "redaction",
                "x0": max(0, x - 60),
                "y0": max(0, y - 10),
                "x1": x + 60,
                "y1": y + 10,
                "color": (1.0, 1.0, 1.0)
            })

        elif tool == "highlight":
            page_annots.append({
                "type": "highlight",
                "x0": max(0, x - 50),
                "y0": max(0, y - 8),
                "x1": x + 50,
                "y1": y + 8,
                "color": (1.0, 0.95, 0.2)
            })

        elif tool == "image":
            img_path, _ = QFileDialog.getOpenFileName(self, "Select Image or Signature Stamp", "", "Images (*.png *.jpg *.jpeg *.bmp)")
            if not img_path:
                return
            with open(img_path, "rb") as f:
                img_bytes = f.read()

            page_annots.append({
                "type": "image",
                "x0": max(0, x - 50),
                "y0": max(0, y - 30),
                "x1": x + 50,
                "y1": y + 30,
                "image_bytes": img_bytes
            })

        self.canvas.annotations = page_annots
        self.canvas.update_canvas()

    def _undo_last_annotation(self):
        page_annots = self.annotations_by_page.get(self.current_page_idx, [])
        if page_annots:
            page_annots.pop()
            self.canvas.annotations = page_annots
            self.canvas.update_canvas()

    def _clear_page_annotations(self):
        self.annotations_by_page[self.current_page_idx] = []
        self.canvas.annotations = []
        self.canvas.update_canvas()

    def on_action_clicked(self):
        if not self.selected_file:
            QMessageBox.warning(self, "No File", "Please select a PDF file first.")
            return

        total_annots = sum(len(items) for items in self.annotations_by_page.values())
        if total_annots == 0:
            QMessageBox.information(self, "No Edits", "No annotations or edits have been placed yet.")
            return

        default_out = os.path.splitext(self.selected_file)[0] + "_edited.pdf"
        out_path, _ = QFileDialog.getSaveFileName(self, "Save Edited PDF", default_out, "PDF Files (*.pdf)")
        if not out_path:
            return

        self.run_async_task(apply_page_annotations, self.selected_file, out_path, self.annotations_by_page)
