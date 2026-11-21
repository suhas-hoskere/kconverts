import os
from typing import Dict, List
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QScrollArea, QGridLayout, QStackedWidget,
    QFrame, QButtonGroup
)
from PyQt6.QtCore import Qt

from src.ui.theme import MODERN_DARK_THEME
from src.ui.components.tool_card import ToolCardWidget
from src.ui.tools import (
    MergeToolView, SplitToolView, OrganizeToolView, RotateToolView, CropToolView,
    CompressToolView, RepairToolView, FlattenToolView, GrayscaleToolView,
    PdfToWordView, WordToPdfView, PdfToExcelView,
    PdfToImagesView, ImagesToPdfView, OcrToolView,
    EditPdfToolView, SignToolView,
    WatermarkToolView, PageNumbersToolView, MetadataToolView,
    ProtectToolView, UnlockToolView
)


TOOLS_REGISTRY = [
    {
        "id": "merge",
        "title": "Merge PDF",
        "desc": "Combine multiple PDFs into one unified document in any order.",
        "icon": "📑",
        "category": "Organize",
        "keywords": "merge combine join bind"
    },
    {
        "id": "split",
        "title": "Split PDF",
        "desc": "Extract separate pages or custom page ranges into individual files.",
        "icon": "✂️",
        "category": "Organize",
        "keywords": "split extract cut separate pages"
    },
    {
        "id": "organize",
        "title": "Organize Pages",
        "desc": "Visual drag-and-drop page sorter, delete and rotate individual pages.",
        "icon": "🗂️",
        "category": "Organize",
        "keywords": "organize sort reorder delete rotate thumbnails"
    },
    {
        "id": "rotate",
        "title": "Rotate PDF",
        "desc": "Rotate all or specific pages of your PDF document permanently.",
        "icon": "🔄",
        "category": "Organize",
        "keywords": "rotate orientation 90 180 270 clockwise angle"
    },
    {
        "id": "crop",
        "title": "Crop PDF",
        "desc": "Trim document margins and adjust visible page boundaries.",
        "icon": "📐",
        "category": "Organize",
        "keywords": "crop trim margin border cut dimensions"
    },


    {
        "id": "compress",
        "title": "Compress PDF",
        "desc": "Reduce PDF file size while keeping maximal visual quality.",
        "icon": "🗜️",
        "category": "Optimize",
        "keywords": "compress reduce shrink downsample size"
    },
    {
        "id": "repair",
        "title": "Repair PDF",
        "desc": "Recover corrupt, unreadable, or malformed PDF documents locally.",
        "icon": "🩹",
        "category": "Optimize",
        "keywords": "repair fix corrupt damaged broken recover xref stream"
    },
    {
        "id": "flatten",
        "title": "Flatten PDF",
        "desc": "Bake interactive form fields and annotations into static graphics.",
        "icon": "📄",
        "category": "Optimize",
        "keywords": "flatten bake forms lock annotations permanent"
    },
    {
        "id": "grayscale",
        "title": "Grayscale PDF",
        "desc": "Convert color documents into crisp monochrome to reduce size and save ink.",
        "icon": "⚫",
        "category": "Optimize",
        "keywords": "grayscale black white monochrome ink print"
    },


    {
        "id": "pdf_to_word",
        "title": "PDF to Word",
        "desc": "Convert PDF documents to editable Microsoft Word (.docx) files.",
        "icon": "📝",
        "category": "Convert",
        "keywords": "pdf to word docx editable text doc"
    },
    {
        "id": "pdf_to_excel",
        "title": "PDF to Excel",
        "desc": "Extract financial tables and data directly into Excel (.xlsx) spreadsheets.",
        "icon": "📊",
        "category": "Convert",
        "keywords": "pdf to excel xlsx sheets spreadsheet table"
    },
    {
        "id": "pdf_to_images",
        "title": "PDF to Images",
        "desc": "Convert every page into high-resolution PNG or JPEG images.",
        "icon": "🖼️",
        "category": "Convert",
        "keywords": "pdf to jpg png image picture photos"
    },
    {
        "id": "ocr",
        "title": "OCR & Text",
        "desc": "Offline neural OCR to extract text from scanned PDFs and images.",
        "icon": "👁️",
        "category": "Convert",
        "keywords": "ocr scan optical character recognition text extract"
    },
    {
        "id": "word_to_pdf",
        "title": "Word to PDF",
        "desc": "Convert DOCX files directly to clean, standard PDF documents.",
        "icon": "📄",
        "category": "Convert",
        "keywords": "word to pdf docx to pdf convert"
    },
    {
        "id": "images_to_pdf",
        "title": "Images to PDF",
        "desc": "Combine JPG, PNG, WebP images into a single cohesive PDF.",
        "icon": "📸",
        "category": "Convert",
        "keywords": "images to pdf photos to pdf jpg to pdf"
    },
    {
        "id": "edit_pdf",
        "title": "Edit PDF",
        "desc": "Visually add text boxes, blackout redaction, whiteout, and images to any page.",
        "icon": "✏️",
        "category": "Edit",
        "keywords": "edit pdf draw text redaction whiteout canvas annotate"
    },
    {
        "id": "sign",
        "title": "Sign PDF",
        "desc": "Apply handwritten signature or stamp with verifiable date stamping.",
        "icon": "✒️",
        "category": "Edit",
        "keywords": "sign signature stamp handwritten draw sign document"
    },
    {
        "id": "watermark",
        "title": "Watermark",
        "desc": "Stamp custom text watermarks across every page with custom angle & opacity.",
        "icon": "💧",
        "category": "Edit",
        "keywords": "watermark stamp confidential copyright"
    },
    {
        "id": "page_numbers",
        "title": "Page Numbers",
        "desc": "Add custom page numbers with selectable positions and formatting.",
        "icon": "🔢",
        "category": "Edit",
        "keywords": "page numbers header footer pagination"
    },
    {
        "id": "metadata",
        "title": "Edit Metadata",
        "desc": "Inspect, update, or strip document author, title, keywords, and properties.",
        "icon": "🏷️",
        "category": "Edit",
        "keywords": "metadata properties author title subject keywords creator info"
    },

    {
        "id": "protect",
        "title": "Protect PDF",
        "desc": "Encrypt your document with AES-256 standard and set permissions.",
        "icon": "🔒",
        "category": "Security",
        "keywords": "protect password encrypt secure lock"
    },
    {
        "id": "unlock",
        "title": "Unlock PDF",
        "desc": "Remove passwords and editing restrictions from an encrypted PDF.",
        "icon": "🔓",
        "category": "Security",
        "keywords": "unlock decrypt remove password unprotect"
    }
]


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FileHub PDF Studio — 100% Offline & Free")
        self.resize(1200, 800)
        self.setMinimumSize(960, 640)

        self.setStyleSheet(MODERN_DARK_THEME)

        self.cards_by_id: Dict[str, ToolCardWidget] = {}
        self.tool_views_by_id: Dict[str, QWidget] = {}

        root_widget = QWidget()
        self.setCentralWidget(root_widget)
        root_layout = QVBoxLayout(root_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        header = self._create_header()
        root_layout.addWidget(header)

        body_layout = QHBoxLayout()
        body_layout.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)

        sidebar = self._create_sidebar()
        body_layout.addWidget(sidebar)

        self.stack = QStackedWidget()
        self.dashboard_widget = self._create_dashboard()
        self.stack.addWidget(self.dashboard_widget)

        self._init_tool_views()

        body_layout.addWidget(self.stack, stretch=1)
        root_layout.addLayout(body_layout, stretch=1)

    def _create_header(self) -> QWidget:
        header = QFrame()
        header.setFixedHeight(64)
        header.setStyleSheet("background-color: #0F172A; border-bottom: 1px solid #1E293B;")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)

        brand_layout = QHBoxLayout()
        brand_layout.setSpacing(10)
        logo_lbl = QLabel("📑")
        logo_lbl.setStyleSheet("font-size: 26px; background: transparent;")
        brand_layout.addWidget(logo_lbl)

        title_vbox = QVBoxLayout()
        title_vbox.setSpacing(2)
        title_vbox.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        title_lbl = QLabel("FileHub PDF Studio")
        title_lbl.setStyleSheet("font-size: 17px; font-weight: 800; color: #F8FAFC; background: transparent;")
        title_vbox.addWidget(title_lbl)

        sub_lbl = QLabel("100% Offline • Free Forever • No File Size Limits")
        sub_lbl.setStyleSheet("font-size: 11px; color: #94A3B8; background: transparent;")
        title_vbox.addWidget(sub_lbl)
        brand_layout.addLayout(title_vbox)
        layout.addLayout(brand_layout)

        layout.addStretch()

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("🔍  Search any tool (e.g. merge, word, compress)...")
        self.search_box.setFixedWidth(340)
        self.search_box.textChanged.connect(self._on_search_text_changed)
        layout.addWidget(self.search_box)

        layout.addSpacing(20)

        badge = QLabel("●  OFFLINE ENGINE READY")
        badge.setStyleSheet(
            "background-color: #064E3B; color: #34D399; font-size: 11px; "
            "font-weight: 700; padding: 6px 14px; border-radius: 20px; border: 1px solid #059669;"
        )
        layout.addWidget(badge)

        return header

    def _create_sidebar(self) -> QWidget:
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(200)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(12, 20, 12, 20)
        layout.setSpacing(6)

        self.nav_group = QButtonGroup(self)
        self.nav_group.setExclusive(True)

        categories = [
            ("All Tools", "all"),
            ("Organize", "Organize"),
            ("Convert", "Convert"),
            ("Optimize", "Optimize"),
            ("Security", "Security"),
            ("Edit", "Edit"),
        ]

        for idx, (label, cat_id) in enumerate(categories):
            btn = QPushButton(f"  {label}")
            btn.setProperty("class", "nav-btn")
            btn.setCheckable(True)
            if idx == 0:
                btn.setChecked(True)
            btn.clicked.connect(lambda checked, c=cat_id: self._on_filter_category(c))
            self.nav_group.addButton(btn)
            layout.addWidget(btn)

        layout.addStretch()

        info_lbl = QLabel("Files are processed in your local RAM.\nNo network requests.")
        info_lbl.setWordWrap(True)
        info_lbl.setStyleSheet("font-size: 11px; color: #64748B; padding: 8px;")
        layout.addWidget(info_lbl)

        return sidebar

    def _create_dashboard(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        container = QWidget()
        v_layout = QVBoxLayout(container)
        v_layout.setContentsMargins(36, 32, 36, 32)
        v_layout.setSpacing(24)

        banner = QVBoxLayout()
        h1 = QLabel("Every tool you need to work with PDFs in one place")
        h1.setStyleSheet("font-size: 24px; font-weight: 800; color: #F8FAFC;")
        banner.addWidget(h1)

        sub = QLabel("Select a tool below to process, convert, or edit your documents completely offline.")
        sub.setStyleSheet("font-size: 14px; color: #94A3B8;")
        banner.addWidget(sub)
        v_layout.addLayout(banner)

        self.grid_container = QWidget()
        self.grid_layout = QGridLayout(self.grid_container)
        self.grid_layout.setSpacing(18)
        self.grid_layout.setContentsMargins(0, 0, 0, 0)

        for idx, info in enumerate(TOOLS_REGISTRY):
            card = ToolCardWidget(
                tool_id=info["id"],
                title=info["title"],
                description=info["desc"],
                icon=info["icon"],
                category=info["category"]
            )
            card.clicked.connect(self._open_tool)
            self.cards_by_id[info["id"]] = card

        self._render_cards_grid(list(self.cards_by_id.keys()))

        v_layout.addWidget(self.grid_container)
        v_layout.addStretch()

        scroll.setWidget(container)
        return scroll

    def _render_cards_grid(self, visible_ids: List[str]):
        while self.grid_layout.count():
            self.grid_layout.takeAt(0)

        cols = 3
        visible_count = 0
        for tool_id in visible_ids:
            if tool_id in self.cards_by_id:
                card = self.cards_by_id[tool_id]
                card.setVisible(True)
                row = visible_count // cols
                col = visible_count % cols
                self.grid_layout.addWidget(card, row, col)
                visible_count += 1

        for tid, card in self.cards_by_id.items():
            if tid not in visible_ids:
                card.setVisible(False)

    def _init_tool_views(self):
        view_classes = {
            "merge": MergeToolView,
            "split": SplitToolView,
            "organize": OrganizeToolView,
            "rotate": RotateToolView,
            "crop": CropToolView,
            "compress": CompressToolView,
            "repair": RepairToolView,
            "flatten": FlattenToolView,
            "grayscale": GrayscaleToolView,
            "pdf_to_word": PdfToWordView,
            "word_to_pdf": WordToPdfView,
            "pdf_to_excel": PdfToExcelView,
            "pdf_to_images": PdfToImagesView,
            "images_to_pdf": ImagesToPdfView,
            "ocr": OcrToolView,
            "edit_pdf": EditPdfToolView,
            "sign": SignToolView,
            "watermark": WatermarkToolView,
            "page_numbers": PageNumbersToolView,
            "metadata": MetadataToolView,
            "protect": ProtectToolView,
            "unlock": UnlockToolView
        }

        for tool_id, cls in view_classes.items():
            view = cls()
            view.back_to_home.connect(self._return_home)
            self.tool_views_by_id[tool_id] = view
            self.stack.addWidget(view)

    def _open_tool(self, tool_id: str):
        if tool_id in self.tool_views_by_id:
            view = self.tool_views_by_id[tool_id]
            self.stack.setCurrentWidget(view)

    def _return_home(self):
        self.stack.setCurrentWidget(self.dashboard_widget)

    def _on_filter_category(self, cat_id: str):
        self._return_home()
        query = self.search_box.text().strip().lower()
        self._filter_tools(query, cat_id)

    def _on_search_text_changed(self, text: str):
        self._return_home()
        self._filter_tools(text.strip().lower(), "all")

    def _filter_tools(self, query: str, category: str):
        matches = []
        for info in TOOLS_REGISTRY:
            if category != "all" and info["category"] != category:
                continue

            if not query:
                matches.append(info["id"])
            else:
                combined = f"{info['title']} {info['desc']} {info['keywords']} {info['category']}".lower()
                if query in combined:
                    matches.append(info["id"])

        self._render_cards_grid(matches)
