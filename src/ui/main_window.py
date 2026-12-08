import os
from typing import Dict, List
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QScrollArea, QGridLayout, QStackedWidget,
    QFrame, QButtonGroup, QGraphicsOpacityEffect, QApplication
)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QObject, QEvent
from PyQt6.QtGui import QCursor, QShortcut, QKeySequence

from src.ui.theme import MODERN_DARK_THEME, MODERN_LIGHT_THEME, LiquidGlassProxyStyle
from src.ui.components.glass_button import GlassButton
from src.ui.components.tool_card import ToolCardWidget
from src.ui.tools import (
    MergeToolView, SplitToolView, OrganizeToolView, RotateToolView, CropToolView,
    RemovePagesToolView, ExtractPagesToolView, NupToolView,
    CompressToolView, RepairToolView, FlattenToolView, GrayscaleToolView,
    InvertColorsToolView, PdfaToolView,
    PdfToWordView, WordToPdfView, PdfToExcelView, ExcelToPdfView,
    PdfToPptxView, PptxToPdfView,
    PdfToImagesView, ImagesToPdfView, OcrToolView, SearchablePdfToolView,
    EditPdfToolView, SignToolView,
    WatermarkToolView, PageNumbersToolView, MetadataToolView, ComparePdfToolView,
    ProtectToolView, UnlockToolView
)


TOOLS_REGISTRY = [
    # Organize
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
        "id": "remove_pages",
        "title": "Remove Pages",
        "desc": "Quickly delete specific pages or ranges from a document.",
        "icon": "🗑️",
        "category": "Organize",
        "keywords": "remove delete discard purge pages"
    },
    {
        "id": "extract_pages",
        "title": "Extract Pages",
        "desc": "Extract chosen pages into a new consolidated document.",
        "icon": "📤",
        "category": "Organize",
        "keywords": "extract select pull copy pages"
    },
    {
        "id": "nup",
        "title": "N-Up & Booklet",
        "desc": "Tile 2 or 4 pages per sheet for handouts, notes, and booklets.",
        "icon": "📰",
        "category": "Organize",
        "keywords": "nup booklet 2-up 4-up handout study tile sheets"
    },

    # Edit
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
        "id": "compare",
        "title": "Compare PDFs",
        "desc": "Compare two revisions of a PDF and generate an audit diff report.",
        "icon": "⚖️",
        "category": "Edit",
        "keywords": "compare diff revision changes version check audit"
    },

    # Optimize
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
        "id": "invert",
        "title": "Invert Colors",
        "desc": "Invert color spectrum for dark mode night reading or contrast printing.",
        "icon": "🌙",
        "category": "Optimize",
        "keywords": "invert dark mode night negative contrast"
    },
    {
        "id": "pdfa",
        "title": "PDF to PDF/A",
        "desc": "Standardize documents for ISO-compliant long-term archiving.",
        "icon": "🏛️",
        "category": "Optimize",
        "keywords": "pdfa archival iso permanent preservation"
    },

    # Convert
    {
        "id": "pdf_to_word",
        "title": "PDF to Word",
        "desc": "Convert PDF documents to editable Microsoft Word (.docx) files.",
        "icon": "📝",
        "category": "Convert",
        "keywords": "pdf to word docx editable text doc"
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
        "id": "pdf_to_excel",
        "title": "PDF to Excel",
        "desc": "Extract financial tables and data directly into Excel (.xlsx) spreadsheets.",
        "icon": "📊",
        "category": "Convert",
        "keywords": "pdf to excel xlsx sheets spreadsheet table"
    },
    {
        "id": "excel_to_pdf",
        "title": "Excel to PDF",
        "desc": "Convert Excel (.xlsx, .xls) workbooks into formatted PDF documents.",
        "icon": "📈",
        "category": "Convert",
        "keywords": "excel to pdf xlsx to pdf sheets spreadsheet"
    },
    {
        "id": "pdf_to_pptx",
        "title": "PDF to PowerPoint",
        "desc": "Convert PDF documents into editable Microsoft PowerPoint (.pptx) slides.",
        "icon": "📽️",
        "category": "Convert",
        "keywords": "pdf to pptx powerpoint slides presentation"
    },
    {
        "id": "pptx_to_pdf",
        "title": "PowerPoint to PDF",
        "desc": "Convert PowerPoint (.pptx, .ppt) decks into standard PDF presentations.",
        "icon": "📑",
        "category": "Convert",
        "keywords": "pptx to pdf powerpoint to pdf convert slides"
    },
    {
        "id": "pdf_to_images",
        "title": "PDF to Images",
        "desc": "Convert every page into high-resolution PNG/JPEG or extract raw photos.",
        "icon": "🖼️",
        "category": "Convert",
        "keywords": "pdf to jpg png image picture photos extract images"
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
        "id": "ocr",
        "title": "OCR & Text",
        "desc": "Offline neural OCR and layout text extraction from scanned pages.",
        "icon": "👁️",
        "category": "Convert",
        "keywords": "ocr scan optical character recognition text extract"
    },
    {
        "id": "searchable_pdf",
        "title": "Searchable PDF",
        "desc": "Embed an invisible OCR text layer to make scanned PDFs searchable.",
        "icon": "🔍",
        "category": "Convert",
        "keywords": "searchable pdf ocr layer findable ctrl+f selectable text"
    },

    # Security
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


class SmoothScrollFilter(QObject):
    """
    Provides a silky-smooth, kinetic inertia scroll with OutCubic deceleration.
    Replaces abrupt stepped jumps with an organic 60/120fps glide.
    """
    def __init__(self, scroll_area: QScrollArea, parent=None):
        super().__init__(parent)
        self.scroll_area = scroll_area
        self.scroll_bar = scroll_area.verticalScrollBar()
        self.anim = QPropertyAnimation(self.scroll_bar, b"value")
        self.anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.anim.setDuration(240)

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.Wheel:
            delta = event.angleDelta().y()
            if delta != 0:
                bar = self.scroll_bar
                step = -int(delta * 0.65)
                if self.anim.state() == QPropertyAnimation.State.Running:
                    current_target = self.anim.endValue()
                else:
                    current_target = bar.value()

                if current_target is None:
                    current_target = bar.value()

                target = max(bar.minimum(), min(bar.maximum(), current_target + step))
                self.anim.stop()
                self.anim.setStartValue(bar.value())
                self.anim.setEndValue(target)
                self.anim.start()
                return True
        return super().eventFilter(obj, event)


class AnimatedStackedWidget(QStackedWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

    def fade_to_widget(self, target_widget, duration=0):
        if self.currentWidget() == target_widget:
            return
        self.setCurrentWidget(target_widget)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # Enforce global LiquidGlassProxyStyle to eliminate dotted focus rectangles
        app = QApplication.instance()
        if app and not isinstance(app.style(), LiquidGlassProxyStyle):
            app.setStyle(LiquidGlassProxyStyle("Fusion"))

        self.setWindowTitle("FileHub PDF Studio — 100% Offline & Free")
        self.resize(1280, 860)
        self.setMinimumSize(960, 640)

        self.is_dark_mode = True
        self.setStyleSheet(MODERN_DARK_THEME)

        self.cards_by_id: Dict[str, ToolCardWidget] = {}
        self.tool_views_by_id: Dict[str, QWidget] = {}
        self.category_buttons: Dict[str, QPushButton] = {}
        self.active_category: str = "all"

        root_widget = QWidget()
        self.setCentralWidget(root_widget)

        root_layout = QVBoxLayout(root_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        header = self._create_header()
        root_layout.addWidget(header)

        # Body Layout: Left Glass Sidebar + Main Content Stack
        body_widget = QWidget()
        body_layout = QHBoxLayout(body_widget)
        body_layout.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)

        self.sidebar = self._create_sidebar()
        body_layout.addWidget(self.sidebar)

        self.stack = AnimatedStackedWidget()
        self.dashboard_widget = self._create_dashboard()
        self.stack.addWidget(self.dashboard_widget)

        self._init_tool_views()

        body_layout.addWidget(self.stack, stretch=1)
        root_layout.addWidget(body_widget, stretch=1)

        # Global Ergonomic Shortcuts (Ctrl+K, Ctrl+F for Search, Esc to return/clear)
        QShortcut(QKeySequence("Ctrl+K"), self, activated=self._focus_search)
        QShortcut(QKeySequence("Ctrl+F"), self, activated=self._focus_search)
        QShortcut(QKeySequence("Escape"), self, activated=self._handle_escape)

    def _focus_search(self):
        if self.stack.currentWidget() != self.dashboard_widget:
            self._return_home()
        self.search_box.setFocus()
        self.search_box.selectAll()

    def _handle_escape(self):
        if self.stack.currentWidget() != self.dashboard_widget:
            self._return_home()
        elif self.search_box.text() or self.search_box.hasFocus():
            self.search_box.clear()
            self.search_box.clearFocus()

    def _create_header(self) -> QWidget:
        header = QFrame()
        header.setFixedHeight(64)
        header.setObjectName("Header")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(24, 0, 24, 0)

        brand_layout = QHBoxLayout()
        brand_layout.setSpacing(10)

        logo_lbl = QLabel("📑")
        logo_lbl.setStyleSheet("font-size: 26px; background: transparent;")
        brand_layout.addWidget(logo_lbl)

        title_vbox = QVBoxLayout()
        title_vbox.setSpacing(1)
        title_vbox.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        title_lbl = QLabel("FileHub PDF Studio")
        title_lbl.setStyleSheet("font-size: 16px; font-weight: 800; color: #FFFFFF; background: transparent; letter-spacing: -0.3px;")
        title_vbox.addWidget(title_lbl)

        sub_lbl = QLabel("100% Offline • Zero Cloud Uploads • Private")
        sub_lbl.setStyleSheet("font-size: 11px; color: #71717A; background: transparent; font-weight: 500;")
        title_vbox.addWidget(sub_lbl)
        brand_layout.addLayout(title_vbox)
        layout.addLayout(brand_layout)

        layout.addStretch()

        self.search_box = QLineEdit()
        self.search_box.setObjectName("SearchBox")
        self.search_box.setClearButtonEnabled(True)
        self.search_box.setPlaceholderText("Search all 32 tools (Ctrl+K)...")
        self.search_box.setFixedWidth(320)
        self.search_box.textChanged.connect(self._on_search_text_changed)
        layout.addWidget(self.search_box)

        layout.addSpacing(16)

        # Theme toggle button
        self.theme_btn = GlassButton("☀️ Light")
        self.theme_btn.setObjectName("SecondaryBtn")
        self.theme_btn.setProperty("class", "secondary-btn")
        self.theme_btn.setFixedHeight(34)
        self.theme_btn.setFixedWidth(90)
        self.theme_btn.clicked.connect(self._toggle_theme)
        layout.addWidget(self.theme_btn)

        return header

    def _toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        if self.is_dark_mode:
            self.setStyleSheet(MODERN_DARK_THEME)
            self.theme_btn.setText("☀️ Light")
        else:
            self.setStyleSheet(MODERN_LIGHT_THEME)
            self.theme_btn.setText("🌙 Dark")

    def _create_sidebar(self) -> QWidget:
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(240)
        s_layout = QVBoxLayout(sidebar)
        s_layout.setContentsMargins(14, 20, 14, 20)
        s_layout.setSpacing(6)

        section_lbl = QLabel("CATEGORIES")
        section_lbl.setObjectName("SidebarSectionTitle")
        section_lbl.setStyleSheet("font-size: 11px; font-weight: 700; color: #71717A; letter-spacing: 1.2px; padding: 4px 10px; background: transparent;")
        s_layout.addWidget(section_lbl)

        self.cat_group = QButtonGroup(self)
        self.cat_group.setExclusive(True)

        categories = [
            ("All Tools", "all", "🗂️"),
            ("Organize", "Organize", "📑"),
            ("Convert", "Convert", "🔄"),
            ("Optimize", "Optimize", "⚡"),
            ("Edit", "Edit", "✏️"),
            ("Security", "Security", "🔒"),
        ]

        for idx, (label, cat_id, icon) in enumerate(categories):
            count = len(TOOLS_REGISTRY) if cat_id == "all" else sum(1 for t in TOOLS_REGISTRY if t["category"] == cat_id)
            btn = GlassButton(f"{icon}   {label:<12}   {count:>2}")
            btn.setObjectName("SidebarItem")
            btn.setProperty("class", "sidebar-item")
            btn.setFixedHeight(40)
            btn.setCheckable(True)
            if idx == 0:
                btn.setChecked(True)
            btn.clicked.connect(lambda checked, c=cat_id: self._on_sidebar_category_clicked(c))
            self.cat_group.addButton(btn)
            s_layout.addWidget(btn)
            self.category_buttons[cat_id] = btn

        s_layout.addStretch()

        info_card = QFrame()
        info_card.setObjectName("SidebarFooterCard")
        info_card.setStyleSheet("""
            QFrame#SidebarFooterCard {
                background: rgba(255, 255, 255, 0.03);
                border: 1px solid rgba(255, 255, 255, 0.08);
                border-top: 1px solid rgba(255, 255, 255, 0.16);
                border-radius: 12px;
                padding: 10px;
            }
        """)
        ic_layout = QVBoxLayout(info_card)
        ic_layout.setContentsMargins(10, 8, 10, 8)
        ic_layout.setSpacing(2)
        ic_title = QLabel("100% Offline & Private")
        ic_title.setStyleSheet("font-size: 11px; font-weight: 700; color: #FFFFFF; background: transparent;")
        ic_layout.addWidget(ic_title)
        ic_sub = QLabel("Files never leave your device.")
        ic_sub.setStyleSheet("font-size: 10px; color: #71717A; background: transparent;")
        ic_layout.addWidget(ic_sub)
        s_layout.addWidget(info_card)

        return sidebar

    def _on_sidebar_category_clicked(self, cat_id: str):
        if self.stack.currentWidget() != self.dashboard_widget:
            self._return_home()
        self._on_filter_category(cat_id)

    def _create_dashboard(self) -> QWidget:
        self.dashboard_scroll = QScrollArea()
        self.dashboard_scroll.setWidgetResizable(True)
        self.dashboard_scroll.verticalScrollBar().setSingleStep(16)

        # Smooth kinetic inertia scroll filter
        self.smooth_scroller = SmoothScrollFilter(self.dashboard_scroll, self)
        self.dashboard_scroll.viewport().installEventFilter(self.smooth_scroller)

        container = QWidget()
        v_layout = QVBoxLayout(container)
        v_layout.setContentsMargins(36, 28, 36, 36)
        v_layout.setSpacing(20)

        banner = QVBoxLayout()
        banner.setSpacing(6)

        tag_lbl = QLabel("LOCAL PDF WORKSUITE")
        tag_lbl.setStyleSheet("font-size: 11px; font-weight: 700; letter-spacing: 1.5px; color: #71717A; background: transparent;")
        banner.addWidget(tag_lbl)

        h1 = QLabel("Every tool you need to work with PDFs in one place")
        h1.setProperty("class", "hero-title")
        banner.addWidget(h1)

        sub = QLabel("Select a tool below to process, convert, or edit your documents completely offline.")
        sub.setProperty("class", "text-muted")
        banner.addWidget(sub)

        # Quick Access popular actions
        quick_layout = QHBoxLayout()
        quick_layout.setSpacing(8)
        quick_lbl = QLabel("✨ Popular:")
        quick_lbl.setStyleSheet("font-size: 12px; font-weight: 600; color: #71717A; background: transparent;")
        quick_layout.addWidget(quick_lbl)

        quick_tools = [
            ("Merge PDF", "merge"),
            ("Compress PDF", "compress"),
            ("PDF to Word", "pdf_to_word"),
            ("Edit PDF", "edit_pdf"),
            ("Protect PDF", "protect"),
        ]
        for label, tool_id in quick_tools:
            qbtn = GlassButton(label)
            qbtn.setProperty("class", "quick-pill")
            qbtn.setFixedHeight(28)
            qbtn.setStyleSheet("""
                QPushButton {
                    background: rgba(255, 255, 255, 0.05);
                    border: 1px solid rgba(255, 255, 255, 0.12);
                    border-top: 1px solid rgba(255, 255, 255, 0.28);
                    border-radius: 14px;
                    padding: 0px 14px;
                    font-size: 11px;
                    font-weight: 600;
                    color: #D4D4D8;
                }
                QPushButton:hover {
                    background: rgba(255, 255, 255, 0.14);
                    border-color: rgba(255, 255, 255, 0.32);
                    color: #FFFFFF;
                }
            """)
            qbtn.clicked.connect(lambda checked, tid=tool_id: self._open_tool(tid))
            quick_layout.addWidget(qbtn)

        quick_layout.addStretch()
        banner.addSpacing(4)
        banner.addLayout(quick_layout)
        v_layout.addLayout(banner)

        self.grid_container = QWidget()
        self.grid_layout = QGridLayout(self.grid_container)
        self.grid_layout.setSpacing(16)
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

        v_layout.addWidget(self.grid_container)

        # Empty Search State Widget
        self.empty_state = QFrame()
        self.empty_state.setObjectName("EmptySearchState")
        self.empty_state.setStyleSheet("""
            QFrame#EmptySearchState {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 rgba(255, 255, 255, 0.05),
                    stop:1 rgba(255, 255, 255, 0.01)
                );
                border: 1px solid rgba(255, 255, 255, 0.10);
                border-top: 1px solid rgba(255, 255, 255, 0.22);
                border-radius: 20px;
                padding: 40px 30px;
            }
        """)
        es_layout = QVBoxLayout(self.empty_state)
        es_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        es_layout.setSpacing(12)

        es_icon = QLabel("🔍")
        es_icon.setStyleSheet("font-size: 44px; background: transparent;")
        es_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        es_layout.addWidget(es_icon)

        self.empty_title = QLabel("No tools found")
        self.empty_title.setStyleSheet("font-size: 18px; font-weight: 700; color: #FFFFFF; background: transparent;")
        self.empty_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        es_layout.addWidget(self.empty_title)

        es_sub = QLabel("Try searching for terms like 'merge', 'word', 'convert', 'sign', or 'compress'.")
        es_sub.setStyleSheet("font-size: 13px; color: #A1A1AA; background: transparent;")
        es_sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        es_layout.addWidget(es_sub)

        clear_search_btn = GlassButton("Clear Search")
        clear_search_btn.setObjectName("SecondaryBtn")
        clear_search_btn.setProperty("class", "secondary-btn")
        clear_search_btn.setFixedWidth(130)
        clear_search_btn.setFixedHeight(34)
        clear_search_btn.clicked.connect(self.search_box.clear)
        es_layout.addWidget(clear_search_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        self.empty_state.setVisible(False)
        v_layout.addWidget(self.empty_state)

        self._render_cards_grid(list(self.cards_by_id.keys()))

        v_layout.addStretch()

        self.dashboard_scroll.setWidget(container)
        return self.dashboard_scroll

    def _render_cards_grid(self, visible_ids: List[str]):
        while self.grid_layout.count():
            self.grid_layout.takeAt(0)

        cols = 4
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

        if visible_count == 0:
            query = self.search_box.text().strip()
            if query:
                self.empty_title.setText(f"No tools found matching '{query}'")
            else:
                self.empty_title.setText("No tools available in this category")
            self.empty_state.setVisible(True)
            self.grid_container.setVisible(False)
        else:
            self.empty_state.setVisible(False)
            self.grid_container.setVisible(True)

    def _init_tool_views(self):
        view_classes = {
            # Organize
            "merge": MergeToolView,
            "split": SplitToolView,
            "organize": OrganizeToolView,
            "rotate": RotateToolView,
            "crop": CropToolView,
            "remove_pages": RemovePagesToolView,
            "extract_pages": ExtractPagesToolView,
            "nup": NupToolView,

            # Optimize
            "compress": CompressToolView,
            "repair": RepairToolView,
            "flatten": FlattenToolView,
            "grayscale": GrayscaleToolView,
            "invert": InvertColorsToolView,
            "pdfa": PdfaToolView,

            # Convert
            "pdf_to_word": PdfToWordView,
            "word_to_pdf": WordToPdfView,
            "pdf_to_excel": PdfToExcelView,
            "excel_to_pdf": ExcelToPdfView,
            "pdf_to_pptx": PdfToPptxView,
            "pptx_to_pdf": PptxToPdfView,
            "pdf_to_images": PdfToImagesView,
            "images_to_pdf": ImagesToPdfView,
            "ocr": OcrToolView,
            "searchable_pdf": SearchablePdfToolView,

            # Edit
            "edit_pdf": EditPdfToolView,
            "sign": SignToolView,
            "watermark": WatermarkToolView,
            "page_numbers": PageNumbersToolView,
            "metadata": MetadataToolView,
            "compare": ComparePdfToolView,

            # Security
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
            self.stack.fade_to_widget(view)

    def _return_home(self):
        self.stack.fade_to_widget(self.dashboard_widget)

    def _on_filter_category(self, cat_id: str):
        self._return_home()
        self.active_category = cat_id
        if cat_id in self.category_buttons:
            self.category_buttons[cat_id].setChecked(True)
        query = self.search_box.text().strip().lower()
        self._filter_tools(query, cat_id)

    def _on_search_text_changed(self, text: str):
        self._return_home()
        query = text.strip().lower()
        self._filter_tools(query, self.active_category)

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
        if hasattr(self, 'dashboard_scroll') and self.dashboard_scroll:
            self.dashboard_scroll.verticalScrollBar().setValue(0)
