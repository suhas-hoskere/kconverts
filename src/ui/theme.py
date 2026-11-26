"""
Theme and Stylesheets for FileHub PDF Studio
Authentic Liquid Glass Design System (Apple visionOS / macOS Sequoia / Linear style).
Zero purple, zero navy tones. 100% pure neutral black (#000000), multi-layer specular gradients,
curved meniscus bevel highlights, frosted glass diffusion, and deep ambient shadows.
"""

MODERN_DARK_THEME = """
/* ==========================================================================
   GLOBAL RESET & BASE CANVAS (Pure Pitch Black #000000)
   ========================================================================== */

* {
    outline: none;
    selection-background-color: rgba(255, 255, 255, 0.22);
    selection-color: #FFFFFF;
}

QMainWindow, QDialog {
    background-color: #000000;
    color: #FFFFFF;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    font-size: 13px;
}

QWidget {
    color: #F4F4F5;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
}

QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* ==========================================================================
   TYPOGRAPHY
   ========================================================================== */

QLabel[class~="hero-title"], QLabel[class="hero-title"], QLabel.hero-title { 
    font-size: 24px; 
    font-weight: 800; 
    color: #FFFFFF; 
    background: transparent; 
}
QLabel[class~="page-title"], QLabel[class="page-title"], QLabel.page-title { 
    font-size: 20px; 
    font-weight: 700; 
    color: #FFFFFF; 
    background: transparent; 
}
QLabel[class~="section-header"], QLabel[class="section-header"], QLabel.section-header { 
    font-size: 14px; 
    font-weight: 700; 
    color: #FFFFFF; 
    background: transparent; 
}
QLabel[class~="label-bold"], QLabel[class="label-bold"], QLabel.label-bold { 
    font-weight: 700; 
    color: #FFFFFF; 
    background: transparent; 
}
QLabel[class~="label-semibold"], QLabel[class="label-semibold"], QLabel.label-semibold { 
    font-weight: 600; 
    color: #FFFFFF; 
    background: transparent; 
}
QLabel[class~="text-muted"], QLabel[class="text-muted"], QLabel.text-muted { 
    font-size: 12px; 
    color: #A1A1AA; 
    background: transparent; 
}
QLabel[class~="file-info"], QLabel[class="file-info"], QLabel.file-info { 
    font-weight: 600; 
    color: #FFFFFF; 
    padding: 3px 0; 
    background: transparent; 
}

/* ==========================================================================
   FROSTED GLASS HEADER BAR & SEARCH
   ========================================================================== */

QFrame#Header {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(20, 20, 22, 0.92),
        stop:1 rgba(8, 8, 10, 0.98)
    );
    border-bottom: 1px solid rgba(255, 255, 255, 0.10);
}

QLineEdit#SearchBox {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.08),
        stop:1 rgba(255, 255, 255, 0.02)
    );
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-top: 1px solid rgba(255, 255, 255, 0.24);
    border-radius: 18px;
    padding: 8px 16px;
    color: #FFFFFF;
    font-size: 13px;
    outline: none;
}
QLineEdit#SearchBox:focus {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.12),
        stop:1 rgba(255, 255, 255, 0.04)
    );
    border: 1px solid rgba(255, 255, 255, 0.35);
    border-top: 1px solid rgba(255, 255, 255, 0.60);
}

/* ==========================================================================
   SIDEBAR & LIQUID GLASS ITEMS
   ========================================================================== */

QFrame#Sidebar {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(14, 14, 16, 0.96),
        stop:1 rgba(6, 6, 8, 0.98)
    );
    border-right: 1px solid rgba(255, 255, 255, 0.10);
}

QPushButton#SidebarItem,
QPushButton[class~="sidebar-item"],
QPushButton[class="sidebar-item"],
QPushButton.sidebar-item {
    min-height: 40px;
    max-height: 40px;
    border-radius: 10px;
    padding: 0px 14px;
    border: 1px solid transparent;
    background: transparent;
    color: #A1A1AA;
    font-size: 13px;
    font-weight: 600;
    text-align: left;
    outline: none;
}

QPushButton#SidebarItem:hover,
QPushButton[class~="sidebar-item"]:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.12),
        stop:1 rgba(255, 255, 255, 0.04)
    );
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-top: 1px solid rgba(255, 255, 255, 0.32);
}

QPushButton#SidebarItem:checked,
QPushButton[class~="sidebar-item"]:checked {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(255, 255, 255, 0.16),
        stop:1 rgba(255, 255, 255, 0.05)
    );
    color: #FFFFFF;
    font-weight: 700;
    border: 1px solid rgba(255, 255, 255, 0.20);
    border-top: 1px solid rgba(255, 255, 255, 0.45);
    border-left: 3px solid #FFFFFF;
}

QPushButton#SidebarItem:checked:hover,
QPushButton[class~="sidebar-item"]:checked:hover {
    background: rgba(255, 255, 255, 0.20);
    color: #FFFFFF;
}

/* ==========================================================================
   CATEGORY BAR & LIQUID GLASS CHIPS (Pills)
   ========================================================================== */

QFrame#CategoryBar {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(18, 18, 20, 0.98),
        stop:1 rgba(6, 6, 8, 0.98)
    );
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

QPushButton#CategoryChip,
QPushButton[class~="category-chip"],
QPushButton[class="category-chip"],
QPushButton.category-chip {
    min-height: 36px;
    max-height: 36px;
    border-radius: 18px;
    padding: 0px 20px;
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-top: 1px solid rgba(255, 255, 255, 0.28);
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.08),
        stop:1 rgba(255, 255, 255, 0.02)
    );
    color: #D4D4D8;
    font-size: 13px;
    font-weight: 600;
    outline: none;
}

QPushButton#CategoryChip:hover,
QPushButton[class~="category-chip"]:hover,
QPushButton[class="category-chip"]:hover,
QPushButton.category-chip:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.16),
        stop:1 rgba(255, 255, 255, 0.05)
    );
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.28);
    border-top: 1px solid rgba(255, 255, 255, 0.48);
}

QPushButton#CategoryChip:checked,
QPushButton[class~="category-chip"]:checked,
QPushButton[class="category-chip"]:checked,
QPushButton.category-chip:checked {
    min-height: 36px;
    max-height: 36px;
    border-radius: 18px;
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF,
        stop:1 #E4E4E7
    );
    color: #000000;
    font-weight: 800;
    border: 1px solid #FFFFFF;
}

QPushButton#CategoryChip:checked:hover,
QPushButton[class~="category-chip"]:checked:hover {
    background: #FFFFFF;
    color: #000000;
    font-weight: 800;
    border: 1px solid #FFFFFF;
}

/* ==========================================================================
   LIQUID GLASS TOOL CARDS & ICON TILES
   ========================================================================== */

QFrame#ToolIconTile {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.12),
        stop:1 rgba(255, 255, 255, 0.03)
    );
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-top: 1px solid rgba(255, 255, 255, 0.38);
    border-radius: 12px;
}

QFrame#ToolCard,
QFrame[class~="tool-card"],
QFrame[class="tool-card"],
QFrame.tool-card {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(255, 255, 255, 0.08),
        stop:0.35 rgba(255, 255, 255, 0.03),
        stop:0.7 rgba(255, 255, 255, 0.015),
        stop:1 rgba(255, 255, 255, 0.005)
    );
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-top: 1px solid rgba(255, 255, 255, 0.28);
    border-left: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 16px;
}

QFrame#ToolCard:hover,
QFrame[class~="tool-card"]:hover,
QFrame[class="tool-card"]:hover,
QFrame.tool-card:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(255, 255, 255, 0.15),
        stop:0.35 rgba(255, 255, 255, 0.07),
        stop:0.7 rgba(255, 255, 255, 0.03),
        stop:1 rgba(255, 255, 255, 0.012)
    );
    border: 1px solid rgba(255, 255, 255, 0.28);
    border-top: 1px solid rgba(255, 255, 255, 0.60);
    border-left: 1px solid rgba(255, 255, 255, 0.40);
}

QFrame#ToolCard:hover QLabel#ToolArrow {
    color: #FFFFFF;
}

QFrame#ToolCard:hover QLabel#ToolCue {
    color: #A1A1AA;
}

QFrame#ToolCard:pressed,
QFrame[class~="tool-card"]:pressed,
QFrame[class="tool-card"]:pressed,
QFrame.tool-card:pressed {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(255, 255, 255, 0.05),
        stop:1 rgba(255, 255, 255, 0.01)
    );
    border: 1px solid rgba(255, 255, 255, 0.40);
}

QLabel[class~="tool-title"], QLabel[class="tool-title"], QLabel.tool-title {
    font-size: 15px;
    font-weight: 700;
    color: #FFFFFF;
    background: transparent;
}

QLabel[class~="tool-desc"], QLabel[class="tool-desc"], QLabel.tool-desc {
    font-size: 12px;
    color: #A1A1AA;
    background: transparent;
    line-height: 1.4;
}

QLabel#ToolBadge,
QLabel[class~="tool-badge"],
QLabel[class="tool-badge"],
QLabel.tool-badge {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.5px;
    padding: 3px 10px;
    border-radius: 10px;
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.10),
        stop:1 rgba(255, 255, 255, 0.03)
    );
    color: #E4E4E7;
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-top: 1px solid rgba(255, 255, 255, 0.28);
}

/* ==========================================================================
   OPTIONS PANELS & CONTAINERS
   ========================================================================== */

QFrame#OptionsPanel,
QFrame[class~="options-panel"],
QFrame[class="options-panel"],
QFrame.options-panel { 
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
    padding: 18px; 
}

/* ==========================================================================
   FROSTED DROP ZONE
   ========================================================================== */

QFrame#DropZone,
QFrame[class~="drop-zone"],
QFrame[class="drop-zone"],
QFrame.drop-zone {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.04),
        stop:1 rgba(255, 255, 255, 0.01)
    );
    border: 2px dashed rgba(255, 255, 255, 0.18);
    border-radius: 16px;
    min-height: 140px;
}
QFrame#DropZone:hover,
QFrame[class~="drop-zone"]:hover,
QFrame[class="drop-zone"]:hover,
QFrame.drop-zone:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.09),
        stop:1 rgba(255, 255, 255, 0.025)
    );
    border: 2px dashed rgba(255, 255, 255, 0.45);
}
QFrame#DropZone[dragOver="true"],
QFrame[class~="drop-zone"][dragOver="true"] {
    background: rgba(255, 255, 255, 0.14);
    border: 2px solid #FFFFFF;
}
QFrame#DropZone[loaded="true"],
QFrame[class~="drop-zone"][loaded="true"] {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.08),
        stop:1 rgba(255, 255, 255, 0.03)
    );
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-top: 1px solid rgba(255, 255, 255, 0.50);
    border-radius: 16px;
}

/* ==========================================================================
   PAGE CARDS (Page Organizer)
   ========================================================================== */

QFrame#PageCard,
QFrame[class~="page-card"],
QFrame[class="page-card"],
QFrame.page-card {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(255, 255, 255, 0.06),
        stop:1 rgba(255, 255, 255, 0.015)
    );
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-top: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 12px;
}
QFrame#PageCard:hover,
QFrame[class~="page-card"]:hover,
QFrame[class="page-card"]:hover,
QFrame.page-card:hover {
    border-color: rgba(255, 255, 255, 0.40);
    border-top: 1px solid rgba(255, 255, 255, 0.60);
    background: rgba(255, 255, 255, 0.08);
}

/* ==========================================================================
   LISTS & QUEUES
   ========================================================================== */

QListWidget, QListView, QTreeView, QTableView {
    background-color: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 12px;
    color: #F4F4F5;
    padding: 8px;
    outline: none;
}
QListWidget::item {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.06),
        stop:1 rgba(255, 255, 255, 0.02)
    );
    color: #F4F4F5;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-top: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 5px;
    font-size: 13px;
}
QListWidget::item:hover {
    background: rgba(255, 255, 255, 0.10);
    border-color: rgba(255, 255, 255, 0.25);
    color: #FFFFFF;
}
QListWidget::item:selected {
    background: rgba(255, 255, 255, 0.18);
    border-color: rgba(255, 255, 255, 0.40);
    color: #FFFFFF;
}

/* ==========================================================================
   ACTION BUTTONS (Liquid Glass & Frosted Mercury)
   ========================================================================== */

QPushButton {
    outline: none;
}
QPushButton:focus {
    outline: none;
}

/* Primary Button (Liquid Mercury White) */
QPushButton#PrimaryBtn,
QPushButton[class~="primary-btn"],
QPushButton[class="primary-btn"],
QPushButton.primary-btn {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF,
        stop:1 #E4E4E7
    );
    color: #000000;
    border: 1px solid #FFFFFF;
    border-radius: 12px;
    min-height: 44px;
    padding: 0px 24px;
    font-weight: 800;
    font-size: 13px;
    letter-spacing: 0.2px;
    outline: none;
}
QPushButton#PrimaryBtn:hover,
QPushButton[class~="primary-btn"]:hover,
QPushButton[class="primary-btn"]:hover,
QPushButton.primary-btn:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 #F4F4F5,
        stop:1 #D4D4D8
    );
    border-color: #F4F4F5;
}
QPushButton#PrimaryBtn:pressed,
QPushButton[class~="primary-btn"]:pressed,
QPushButton[class="primary-btn"]:pressed,
QPushButton.primary-btn:pressed {
    background: #D4D4D8;
    padding-top: 2px;
}
QPushButton#PrimaryBtn:disabled,
QPushButton[class~="primary-btn"]:disabled,
QPushButton[class="primary-btn"]:disabled,
QPushButton.primary-btn:disabled {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.06);
    color: #52525B;
}

/* Secondary Button (Liquid Glass Translucent) */
QPushButton#SecondaryBtn,
QPushButton[class~="secondary-btn"],
QPushButton[class="secondary-btn"],
QPushButton.secondary-btn {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.09),
        stop:1 rgba(255, 255, 255, 0.03)
    );
    color: #F4F4F5;
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-top: 1px solid rgba(255, 255, 255, 0.28);
    border-radius: 10px;
    min-height: 36px;
    padding: 0px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton#SecondaryBtn:hover,
QPushButton[class~="secondary-btn"]:hover,
QPushButton[class="secondary-btn"]:hover,
QPushButton.secondary-btn:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.16),
        stop:1 rgba(255, 255, 255, 0.06)
    );
    border-color: rgba(255, 255, 255, 0.32);
    border-top: 1px solid rgba(255, 255, 255, 0.52);
    color: #FFFFFF;
}
QPushButton#SecondaryBtn:pressed,
QPushButton[class~="secondary-btn"]:pressed,
QPushButton[class="secondary-btn"]:pressed,
QPushButton.secondary-btn:pressed {
    background: rgba(255, 255, 255, 0.04);
    padding-top: 2px;
}

/* Danger / Destructive Button (Smoked Rose Glass) */
QPushButton#DangerBtn,
QPushButton[class~="danger-btn"],
QPushButton[class="danger-btn"],
QPushButton.danger-btn {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(239, 68, 68, 0.08),
        stop:1 rgba(239, 68, 68, 0.02)
    );
    color: #EF4444;
    border: 1px solid rgba(239, 68, 68, 0.22);
    border-top: 1px solid rgba(239, 68, 68, 0.40);
    border-radius: 10px;
    min-height: 34px;
    padding: 0px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton#DangerBtn:hover,
QPushButton[class~="danger-btn"]:hover,
QPushButton[class="danger-btn"]:hover,
QPushButton.danger-btn:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(239, 68, 68, 0.18),
        stop:1 rgba(239, 68, 68, 0.06)
    );
    border-color: rgba(239, 68, 68, 0.45);
    border-top: 1px solid rgba(239, 68, 68, 0.70);
    color: #F87171;
}
QPushButton#DangerBtn:pressed,
QPushButton[class~="danger-btn"]:pressed,
QPushButton[class="danger-btn"]:pressed,
QPushButton.danger-btn:pressed {
    background: rgba(239, 68, 68, 0.12);
    padding-top: 2px;
}

/* Micro Action Button (Thumbnail / PageCard Controls) */
QPushButton#MicroBtn,
QPushButton[class~="micro-btn"],
QPushButton[class="micro-btn"],
QPushButton.micro-btn {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.08),
        stop:1 rgba(255, 255, 255, 0.02)
    );
    color: #E4E4E7;
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-top: 1px solid rgba(255, 255, 255, 0.28);
    border-radius: 8px;
    font-size: 12px;
    font-weight: 700;
    outline: none;
}
QPushButton#MicroBtn:hover,
QPushButton[class~="micro-btn"]:hover,
QPushButton[class="micro-btn"]:hover,
QPushButton.micro-btn:hover {
    background: rgba(255, 255, 255, 0.18);
    border-color: rgba(255, 255, 255, 0.35);
    border-top: 1px solid rgba(255, 255, 255, 0.60);
    color: #FFFFFF;
}
QPushButton#MicroBtn:pressed,
QPushButton[class~="micro-btn"]:pressed,
QPushButton[class="micro-btn"]:pressed,
QPushButton.micro-btn:pressed {
    background: rgba(255, 255, 255, 0.06);
}

/* ==========================================================================
   INPUT FIELDS & CONTROLS (Liquid Glass Insets)
   ========================================================================== */

QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.06),
        stop:1 rgba(255, 255, 255, 0.02)
    );
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-top: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 10px;
    padding: 8px 14px;
    color: #FFFFFF;
    font-size: 13px;
    outline: none;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QTextEdit:focus, QPlainTextEdit:focus {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(255, 255, 255, 0.10),
        stop:1 rgba(255, 255, 255, 0.04)
    );
    border: 1px solid rgba(255, 255, 255, 0.40);
    border-top: 1px solid rgba(255, 255, 255, 0.65);
}

/* SpinBox arrows */
QSpinBox::up-button, QDoubleSpinBox::up-button {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 22px;
    border-left: 1px solid rgba(255, 255, 255, 0.12);
    border-bottom: 1px solid rgba(255, 255, 255, 0.10);
    border-top-right-radius: 9px;
    background: rgba(255, 255, 255, 0.05);
}
QSpinBox::down-button, QDoubleSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: bottom right;
    width: 22px;
    border-left: 1px solid rgba(255, 255, 255, 0.12);
    border-bottom-right-radius: 9px;
    background: rgba(255, 255, 255, 0.05);
}
QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover,
QSpinBox::down-button:hover, QDoubleSpinBox::down-button:hover {
    background: rgba(255, 255, 255, 0.16);
}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {
    image: url(src/ui/assets/arrow_up.png);
    width: 10px;
    height: 10px;
}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {
    image: url(src/ui/assets/arrow_down.png);
    width: 10px;
    height: 10px;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 10px;
    font-size: 13px;
    color: #F4F4F5;
    outline: none;
}
QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border-radius: 9px;
    border: 1.5px solid rgba(255, 255, 255, 0.32);
    background-color: rgba(255, 255, 255, 0.04);
}
QRadioButton::indicator:hover {
    border-color: #FFFFFF;
    background-color: rgba(255, 255, 255, 0.12);
}
QRadioButton::indicator:checked {
    background-color: #FFFFFF;
    border: 5px solid #000000;
    border-radius: 9px;
}

QCheckBox {
    spacing: 10px;
    font-size: 13px;
    color: #F4F4F5;
    outline: none;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 1.5px solid rgba(255, 255, 255, 0.32);
    background-color: rgba(255, 255, 255, 0.04);
}
QCheckBox::indicator:hover {
    border-color: #FFFFFF;
    background-color: rgba(255, 255, 255, 0.12);
}
QCheckBox::indicator:checked {
    background-color: #FFFFFF;
    border-color: #FFFFFF;
    image: url(src/ui/assets/check.png);
}

/* Dropdown Menu */
QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 26px;
    border-left: none;
}
QComboBox::down-arrow {
    image: url(src/ui/assets/chevron_down.png);
    width: 12px;
    height: 12px;
}
QComboBox QAbstractItemView {
    background-color: #0A0A0A;
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 10px;
    color: #F4F4F5;
    selection-background-color: rgba(255, 255, 255, 0.16);
    selection-color: #FFFFFF;
    padding: 6px;
}

/* Progress Bar */
QProgressBar {
    background-color: rgba(255, 255, 255, 0.08);
    border: none;
    border-radius: 6px;
    height: 10px;
    text-align: center;
    color: #FFFFFF;
    font-size: 10px;
    font-weight: 700;
}
QProgressBar::chunk {
    background-color: #FFFFFF;
    border-radius: 6px;
}

/* Minimalist Liquid Glass Scrollbar */
QScrollBar:vertical {
    background: transparent;
    width: 8px;
    margin: 2px 2px 2px 0px;
}
QScrollBar::handle:vertical {
    background: rgba(255, 255, 255, 0.20);
    min-height: 28px;
    border-radius: 4px;
}
QScrollBar::handle:vertical:hover {
    background: rgba(255, 255, 255, 0.45);
}
QScrollBar::handle:vertical:pressed {
    background: rgba(255, 255, 255, 0.65);
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
    background: transparent;
}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: transparent;
}

QScrollBar:horizontal {
    background: transparent;
    height: 8px;
    margin: 0px 2px 2px 2px;
}
QScrollBar::handle:horizontal {
    background: rgba(255, 255, 255, 0.20);
    min-width: 28px;
    border-radius: 4px;
}
QScrollBar::handle:horizontal:hover {
    background: rgba(255, 255, 255, 0.45);
}
QScrollBar::handle:horizontal:pressed {
    background: rgba(255, 255, 255, 0.65);
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
    background: transparent;
}
QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
    background: transparent;
}

/* Dialogs & MessageBoxes */
QDialog, QMessageBox {
    background-color: #0A0A0A;
    color: #FFFFFF;
}
QMessageBox QLabel {
    color: #FFFFFF;
    font-size: 13px;
}
QMessageBox QPushButton {
    background-color: #FFFFFF;
    color: #000000;
    border: 1px solid #FFFFFF;
    border-radius: 8px;
    padding: 6px 18px;
    font-weight: 700;
    outline: none;
    min-width: 70px;
}
QMessageBox QPushButton:hover {
    background-color: #E4E4E7;
}

/* ToolTip */
QToolTip {
    background-color: #0A0A0A;
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 0.20);
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 11px;
}
"""


MODERN_LIGHT_THEME = """
/* ==========================================================================
   GLOBAL RESET & BASE CANVAS (Light Minimalist)
   ========================================================================== */

* {
    outline: none;
}

QMainWindow, QDialog {
    background-color: #FAFAFA;
    color: #09090B;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    font-size: 13px;
}

QWidget {
    color: #09090B;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
}

QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* Typography */
QLabel[class~="hero-title"], QLabel[class="hero-title"], QLabel.hero-title { font-size: 24px; font-weight: 800; color: #09090B; background: transparent; }
QLabel[class~="page-title"], QLabel[class="page-title"], QLabel.page-title { font-size: 20px; font-weight: 700; color: #09090B; background: transparent; }
QLabel[class~="section-header"], QLabel[class="section-header"], QLabel.section-header { font-size: 14px; font-weight: 700; color: #09090B; background: transparent; }
QLabel[class~="label-bold"], QLabel[class="label-bold"], QLabel.label-bold { font-weight: 700; color: #09090B; background: transparent; }
QLabel[class~="label-semibold"], QLabel[class="label-semibold"], QLabel.label-semibold { font-weight: 600; color: #09090B; background: transparent; }
QLabel[class~="text-muted"], QLabel[class="text-muted"], QLabel.text-muted { font-size: 12px; color: #71717A; background: transparent; }
QLabel[class~="file-info"], QLabel[class="file-info"], QLabel.file-info { font-weight: 600; color: #09090B; padding: 3px 0; background: transparent; }

/* Header Bar */
QFrame#Header {
    background-color: #FFFFFF;
    border-bottom: 1px solid #E4E4E7;
}

/* Sidebar (Light Theme) */
QFrame#Sidebar {
    background-color: #F4F4F5;
    border-right: 1px solid #E4E4E7;
}

QPushButton#SidebarItem,
QPushButton[class~="sidebar-item"],
QPushButton[class="sidebar-item"],
QPushButton.sidebar-item {
    min-height: 40px;
    max-height: 40px;
    border-radius: 10px;
    padding: 0px 14px;
    border: 1px solid transparent;
    background: transparent;
    color: #52525B;
    font-size: 13px;
    font-weight: 600;
    text-align: left;
    outline: none;
}

QPushButton#SidebarItem:hover,
QPushButton[class~="sidebar-item"]:hover {
    background-color: #E4E4E7;
    color: #09090B;
}

QPushButton#SidebarItem:checked,
QPushButton[class~="sidebar-item"]:checked {
    background-color: #09090B;
    color: #FFFFFF;
    font-weight: 700;
}

QPushButton#SidebarItem:checked:hover,
QPushButton[class~="sidebar-item"]:checked:hover {
    background-color: #18181B;
    color: #FFFFFF;
}

QLineEdit#SearchBox {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 18px;
    padding: 8px 16px;
    color: #09090B;
    font-size: 13px;
    outline: none;
}
QLineEdit#SearchBox:focus {
    border-color: #09090B;
}

/* Category Filter Bar / Chips */
QFrame#CategoryBar {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 rgba(248, 248, 250, 0.98),
        stop:1 rgba(240, 240, 243, 0.98)
    );
    border-bottom: 1px solid rgba(0, 0, 0, 0.08);
}

QPushButton#CategoryChip,
QPushButton[class~="category-chip"],
QPushButton[class="category-chip"],
QPushButton.category-chip {
    min-height: 36px;
    max-height: 36px;
    border-radius: 18px;
    padding: 0px 20px;
    border: 1px solid #E4E4E7;
    background-color: #FFFFFF;
    color: #71717A;
    font-size: 13px;
    font-weight: 600;
    outline: none;
}
QPushButton#CategoryChip:hover,
QPushButton[class~="category-chip"]:hover,
QPushButton[class="category-chip"]:hover,
QPushButton.category-chip:hover {
    background-color: #F4F4F5;
    color: #09090B;
    border-color: #D4D4D8;
}
QPushButton#CategoryChip:checked,
QPushButton[class~="category-chip"]:checked,
QPushButton[class="category-chip"]:checked,
QPushButton.category-chip:checked {
    min-height: 36px;
    max-height: 36px;
    border-radius: 18px;
    background-color: #09090B;
    color: #FFFFFF;
    font-weight: 700;
    border: 1px solid #09090B;
}
QPushButton#CategoryChip:checked:hover,
QPushButton[class~="category-chip"]:checked:hover {
    background-color: #18181B;
    color: #FFFFFF;
    font-weight: 700;
    border: 1px solid #18181B;
}

/* Tool Cards & Icon Tiles */
QFrame#ToolIconTile {
    background-color: #F4F4F5;
    border: 1px solid #E4E4E7;
    border-radius: 12px;
}

QFrame#ToolCard,
QFrame[class~="tool-card"],
QFrame[class="tool-card"],
QFrame.tool-card {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 16px;
}
QFrame#ToolCard:hover,
QFrame[class~="tool-card"]:hover,
QFrame[class="tool-card"]:hover,
QFrame.tool-card:hover {
    background-color: #FAFAFA;
    border: 1px solid #09090B;
}
QFrame#ToolCard:pressed,
QFrame[class~="tool-card"]:pressed,
QFrame[class="tool-card"]:pressed,
QFrame.tool-card:pressed {
    background-color: #F4F4F5;
    border: 1px solid #27272A;
}

/* Drop Zone */
QFrame#DropZone,
QFrame[class~="drop-zone"],
QFrame[class="drop-zone"],
QFrame.drop-zone {
    background-color: #FFFFFF;
    border: 2px dashed #D4D4D8;
    border-radius: 16px;
    min-height: 140px;
}
QFrame#DropZone:hover,
QFrame[class~="drop-zone"]:hover,
QFrame[class="drop-zone"]:hover,
QFrame.drop-zone:hover {
    background-color: #F4F4F5;
    border: 2px dashed #09090B;
}
QFrame#DropZone[dragOver="true"],
QFrame[class~="drop-zone"][dragOver="true"] {
    background-color: #F4F4F5;
    border: 2px solid #09090B;
}
QFrame#DropZone[loaded="true"],
QFrame[class~="drop-zone"][loaded="true"] {
    background-color: #FFFFFF;
    border: 1px solid rgba(0, 0, 0, 0.16);
    border-top: 1px solid rgba(0, 0, 0, 0.30);
    border-radius: 16px;
}

QLabel[class~="tool-title"], QLabel[class="tool-title"], QLabel.tool-title {
    font-size: 15px;
    font-weight: 700;
    color: #09090B;
    background: transparent;
}
QLabel[class~="tool-desc"], QLabel[class="tool-desc"], QLabel.tool-desc {
    font-size: 12px;
    color: #71717A;
    background: transparent;
}
QLabel#ToolBadge,
QLabel[class~="tool-badge"],
QLabel[class="tool-badge"],
QLabel.tool-badge {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.5px;
    padding: 3px 10px;
    border-radius: 10px;
    background-color: #F4F4F5;
    color: #09090B;
    border: 1px solid #E4E4E7;
}

/* Options Panel */
QFrame#OptionsPanel,
QFrame[class~="options-panel"],
QFrame[class="options-panel"],
QFrame.options-panel { 
    background-color: #FFFFFF; 
    border: 1px solid #E4E4E7; 
    border-radius: 16px; 
    padding: 18px; 
}

/* Page Card in Page Organizer */
QFrame#PageCard,
QFrame[class~="page-card"],
QFrame[class="page-card"],
QFrame.page-card {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 12px;
}
QFrame#PageCard:hover,
QFrame[class~="page-card"]:hover,
QFrame[class="page-card"]:hover,
QFrame.page-card:hover {
    border-color: #09090B;
    background-color: #FAFAFA;
}

/* Lists & File Queues */
QListWidget, QListView, QTreeView, QTableView {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 12px;
    color: #09090B;
    padding: 8px;
    outline: none;
}
QListWidget::item {
    background-color: #FAFAFA;
    color: #09090B;
    border: 1px solid #E4E4E7;
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 5px;
    font-size: 13px;
}
QListWidget::item:hover {
    background-color: #F4F4F5;
    border-color: #09090B;
}
QListWidget::item:selected {
    background-color: #09090B;
    border-color: #09090B;
    color: #FFFFFF;
}

/* Action Buttons */
QPushButton {
    outline: none;
}
QPushButton:focus {
    outline: none;
}

QPushButton#PrimaryBtn,
QPushButton[class~="primary-btn"],
QPushButton[class="primary-btn"],
QPushButton.primary-btn {
    background-color: #09090B;
    color: #FFFFFF;
    border: 1px solid #09090B;
    border-radius: 12px;
    min-height: 44px;
    padding: 0px 24px;
    font-weight: 800;
    font-size: 13px;
    letter-spacing: 0.2px;
    outline: none;
}
QPushButton#PrimaryBtn:hover,
QPushButton[class~="primary-btn"]:hover,
QPushButton[class="primary-btn"]:hover,
QPushButton.primary-btn:hover {
    background-color: #27272A;
    border-color: #27272A;
}
QPushButton#PrimaryBtn:pressed,
QPushButton[class~="primary-btn"]:pressed,
QPushButton[class="primary-btn"]:pressed,
QPushButton.primary-btn:pressed {
    background-color: #3F3F46;
    padding-top: 2px;
}
QPushButton#PrimaryBtn:disabled,
QPushButton[class~="primary-btn"]:disabled,
QPushButton[class="primary-btn"]:disabled,
QPushButton.primary-btn:disabled {
    background-color: #E4E4E7;
    border-color: #E4E4E7;
    color: #A1A1AA;
}

QPushButton#SecondaryBtn,
QPushButton[class~="secondary-btn"],
QPushButton[class="secondary-btn"],
QPushButton.secondary-btn {
    background-color: #FFFFFF;
    color: #09090B;
    border: 1px solid #E4E4E7;
    border-radius: 10px;
    min-height: 36px;
    padding: 0px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton#SecondaryBtn:hover,
QPushButton[class~="secondary-btn"]:hover,
QPushButton[class="secondary-btn"]:hover,
QPushButton.secondary-btn:hover {
    background-color: #F4F4F5;
    border-color: #D4D4D8;
    color: #09090B;
}
QPushButton#SecondaryBtn:pressed,
QPushButton[class~="secondary-btn"]:pressed,
QPushButton[class="secondary-btn"]:pressed,
QPushButton.secondary-btn:pressed {
    background-color: #E4E4E7;
    padding-top: 2px;
}

/* Danger / Destructive Button */
QPushButton#DangerBtn,
QPushButton[class~="danger-btn"],
QPushButton[class="danger-btn"],
QPushButton.danger-btn {
    background-color: #FEF2F2;
    color: #DC2626;
    border: 1px solid #FECACA;
    border-radius: 10px;
    min-height: 34px;
    padding: 0px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton#DangerBtn:hover,
QPushButton[class~="danger-btn"]:hover,
QPushButton[class="danger-btn"]:hover,
QPushButton.danger-btn:hover {
    background-color: #FEE2E2;
    border-color: #FCA5A5;
    color: #B91C1C;
}
QPushButton#DangerBtn:pressed,
QPushButton[class~="danger-btn"]:pressed,
QPushButton[class="danger-btn"]:pressed,
QPushButton.danger-btn:pressed {
    background-color: #FECACA;
    padding-top: 2px;
}

/* Micro Action Button */
QPushButton#MicroBtn,
QPushButton[class~="micro-btn"],
QPushButton[class="micro-btn"],
QPushButton.micro-btn {
    background-color: #F4F4F5;
    color: #09090B;
    border: 1px solid #E4E4E7;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 700;
    outline: none;
}
QPushButton#MicroBtn:hover,
QPushButton[class~="micro-btn"]:hover,
QPushButton[class="micro-btn"]:hover,
QPushButton.micro-btn:hover {
    background-color: #E4E4E7;
    border-color: #D4D4D8;
}
QPushButton#MicroBtn:pressed,
QPushButton[class~="micro-btn"]:pressed,
QPushButton[class="micro-btn"]:pressed,
QPushButton.micro-btn:pressed {
    background-color: #D4D4D8;
}

/* Input Fields */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 10px;
    padding: 8px 14px;
    color: #09090B;
    font-size: 13px;
    outline: none;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QTextEdit:focus, QPlainTextEdit:focus {
    border: 1px solid #09090B;
    background-color: #FFFFFF;
}

/* SpinBox arrows */
QSpinBox::up-button, QDoubleSpinBox::up-button {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 22px;
    border-left: 1px solid #E4E4E7;
    border-bottom: 1px solid #E4E4E7;
    border-top-right-radius: 9px;
    background: #FAFAFA;
}
QSpinBox::down-button, QDoubleSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: bottom right;
    width: 22px;
    border-left: 1px solid #E4E4E7;
    border-bottom-right-radius: 9px;
    background: #FAFAFA;
}
QSpinBox::up-button:hover, QDoubleSpinBox::up-button:hover,
QSpinBox::down-button:hover, QDoubleSpinBox::down-button:hover {
    background: #F4F4F5;
}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {
    image: url(src/ui/assets/arrow_up_dark.png);
    width: 10px;
    height: 10px;
}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {
    image: url(src/ui/assets/arrow_down_dark.png);
    width: 10px;
    height: 10px;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 10px;
    font-size: 13px;
    color: #09090B;
    outline: none;
}
QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border-radius: 9px;
    border: 1.5px solid #D4D4D8;
    background-color: #FFFFFF;
}
QRadioButton::indicator:hover {
    border-color: #09090B;
    background-color: #FAFAFA;
}
QRadioButton::indicator:checked {
    background-color: #09090B;
    border: 5px solid #FFFFFF;
    border-radius: 9px;
}

QCheckBox {
    spacing: 10px;
    font-size: 13px;
    color: #09090B;
    outline: none;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 1.5px solid #D4D4D8;
    background-color: #FFFFFF;
}
QCheckBox::indicator:hover {
    border-color: #09090B;
    background-color: #FAFAFA;
}
QCheckBox::indicator:checked {
    background-color: #09090B;
    border-color: #09090B;
    image: url(src/ui/assets/check_white.png);
}

/* Dropdown */
QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 26px;
    border-left: none;
}
QComboBox::down-arrow {
    image: url(src/ui/assets/chevron_down_dark.png);
    width: 12px;
    height: 12px;
}
QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 10px;
    color: #09090B;
    selection-background-color: #F4F4F5;
    selection-color: #09090B;
    padding: 6px;
}

/* Progress Bar */
QProgressBar {
    background-color: #E4E4E7;
    border: none;
    border-radius: 6px;
    height: 10px;
    text-align: center;
    color: #09090B;
    font-size: 10px;
    font-weight: 700;
}
QProgressBar::chunk {
    background-color: #09090B;
    border-radius: 6px;
}

/* Minimalist Scrollbar */
QScrollBar:vertical {
    background: transparent;
    width: 8px;
    margin: 2px 2px 2px 0px;
}
QScrollBar::handle:vertical {
    background: #D4D4D8;
    min-height: 28px;
    border-radius: 4px;
}
QScrollBar::handle:vertical:hover {
    background: #A1A1AA;
}
QScrollBar::handle:vertical:pressed {
    background: #71717A;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
    background: transparent;
}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: transparent;
}

QScrollBar:horizontal {
    background: transparent;
    height: 8px;
    margin: 0px 2px 2px 2px;
}
QScrollBar::handle:horizontal {
    background: #D4D4D8;
    min-width: 28px;
    border-radius: 4px;
}
QScrollBar::handle:horizontal:hover {
    background: #A1A1AA;
}
QScrollBar::handle:horizontal:pressed {
    background: #71717A;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
    background: transparent;
}
QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
    background: transparent;
}

/* Dialogs & MessageBoxes */
QDialog, QMessageBox {
    background-color: #FFFFFF;
    color: #09090B;
}
QMessageBox QLabel {
    color: #09090B;
    font-size: 13px;
}
QMessageBox QPushButton {
    background-color: #09090B;
    color: #FFFFFF;
    border: 1px solid #09090B;
    border-radius: 8px;
    padding: 6px 18px;
    font-weight: 700;
    outline: none;
    min-width: 70px;
}
QMessageBox QPushButton:hover {
    background-color: #27272A;
}

/* ToolTip */
QToolTip {
    background-color: #FFFFFF;
    color: #09090B;
    border: 1px solid #E4E4E7;
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 11px;
}
"""

from PyQt6.QtWidgets import QProxyStyle, QStyle, QStyleOptionButton


class LiquidGlassProxyStyle(QProxyStyle):
    """
    Application-wide Proxy Style that enforces clean liquid glass aesthetics
    and permanently suppresses native dotted focus frames (PE_FrameFocusRect
    and State_HasFocus in CE_PushButtonLabel) across all buttons, chips, and controls.
    """
    def drawPrimitive(self, element, option, painter, widget=None):
        if element == QStyle.PrimitiveElement.PE_FrameFocusRect:
            return  # Suppress dotted focus outline globally
        super().drawPrimitive(element, option, painter, widget)

    def drawControl(self, element, option, painter, widget=None):
        if element == QStyle.ControlElement.CE_PushButtonLabel:
            if isinstance(option, QStyleOptionButton):
                opt = QStyleOptionButton(option)
                opt.state &= ~QStyle.StateFlag.State_HasFocus
                super().drawControl(element, opt, painter, widget)
                return
        super().drawControl(element, option, painter, widget)

