"""
Theme and Stylesheets for FileHub PDF Studio
Pure Black & Glassmorphism Design System (Linear / Apple / Raycast aesthetic).
Zero purple, zero navy tones. 100% pure neutral black, subtle frosted glass layers,
crisp translucent borders, high-contrast monochrome accents.
"""

MODERN_DARK_THEME = """
/* Base Window & Global Reset */

/* Typography & Container Classes */
QLabel.hero-title { font-size: 24px; font-weight: 800; color: #FFFFFF; background: transparent; }
QLabel.page-title { font-size: 20px; font-weight: 700; color: #FFFFFF; background: transparent; }
QLabel.section-header { font-size: 14px; font-weight: 700; color: #FFFFFF; background: transparent; }
QLabel.label-bold { font-weight: 700; color: #FFFFFF; background: transparent; }
QLabel.label-semibold { font-weight: 600; color: #FFFFFF; background: transparent; }
QLabel.text-muted { font-size: 12px; color: #A1A1AA; background: transparent; }
QLabel.file-info { font-weight: 600; color: #F4F4F5; padding: 3px 0; background: transparent; }
QFrame.options-panel, QFrame#OptionsPanel { 
    background-color: rgba(255, 255, 255, 0.03); 
    border: 1px solid rgba(255, 255, 255, 0.08); 
    border-radius: 14px; 
    padding: 16px; 
}

* {
    outline: none;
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

/* Scroll Area */
QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* Header Bar */
QFrame#Header {
    background-color: #050505;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

/* Category Filter Bar / Chips */
QFrame#CategoryBar {
    background-color: transparent;
    border: none;
}

QPushButton.category-chip {
    padding: 7px 18px;
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.10);
    background-color: rgba(255, 255, 255, 0.04);
    color: #A1A1AA;
    font-size: 13px;
    font-weight: 600;
    outline: none;
}
QPushButton.category-chip:hover {
    background-color: rgba(255, 255, 255, 0.10);
    color: #FFFFFF;
    border-color: rgba(255, 255, 255, 0.22);
}
QPushButton.category-chip:checked {
    background-color: #FFFFFF;
    color: #000000;
    font-weight: 700;
    border: 1px solid #FFFFFF;
}

/* Tool Cards - Glassmorphism */
QFrame.tool-card {
    background-color: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
}
QFrame.tool-card:hover {
    background-color: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.22);
}
QFrame.tool-card:pressed {
    background-color: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.35);
}

/* Drop Zone - Frosted Dashed Container */
QFrame.drop-zone, QFrame#DropZone {
    background-color: rgba(255, 255, 255, 0.02);
    border: 2px dashed rgba(255, 255, 255, 0.14);
    border-radius: 14px;
    min-height: 135px;
}
QFrame.drop-zone:hover, QFrame#DropZone:hover {
    background-color: rgba(255, 255, 255, 0.05);
    border: 2px dashed rgba(255, 255, 255, 0.35);
}
QFrame.drop-zone[dragOver="true"] {
    background-color: rgba(255, 255, 255, 0.08);
    border: 2px solid #FFFFFF;
}

QLabel.tool-title {
    font-size: 15px;
    font-weight: 700;
    color: #FFFFFF;
    background: transparent;
}
QLabel.tool-desc {
    font-size: 12px;
    color: #A1A1AA;
    background: transparent;
}
QLabel.tool-badge {
    font-size: 11px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 6px;
    background-color: rgba(255, 255, 255, 0.06);
    color: #E4E4E7;
    border: 1px solid rgba(255, 255, 255, 0.12);
}

/* Page Card in Page Organizer */
QFrame.page-card {
    background-color: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
}
QFrame.page-card:hover {
    border-color: rgba(255, 255, 255, 0.25);
    background-color: rgba(255, 255, 255, 0.07);
}

/* Lists & File Queues */
QListWidget, QListView, QTreeView, QTableView {
    background-color: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
    color: #F4F4F5;
    padding: 6px;
    outline: none;
}
QListWidget::item {
    background-color: rgba(255, 255, 255, 0.04);
    color: #F4F4F5;
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 4px;
    font-size: 13px;
}
QListWidget::item:hover {
    background-color: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.22);
    color: #FFFFFF;
}
QListWidget::item:selected {
    background-color: rgba(255, 255, 255, 0.16);
    border-color: rgba(255, 255, 255, 0.35);
    color: #FFFFFF;
}

/* Action Buttons */
QPushButton {
    outline: none;
}
QPushButton:focus {
    outline: none;
}

QPushButton.primary-btn {
    background-color: #FFFFFF;
    color: #000000;
    border: 1px solid #FFFFFF;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 13px;
    outline: none;
}
QPushButton.primary-btn:hover {
    background-color: #E4E4E7;
    border-color: #E4E4E7;
}
QPushButton.primary-btn:pressed {
    background-color: #D4D4D8;
    border-color: #D4D4D8;
    padding-top: 12px;
    padding-bottom: 8px;
}
QPushButton.primary-btn:disabled {
    background-color: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.06);
    color: #52525B;
}

QPushButton.secondary-btn {
    background-color: rgba(255, 255, 255, 0.06);
    color: #F4F4F5;
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton.secondary-btn:hover {
    background-color: rgba(255, 255, 255, 0.12);
    border-color: rgba(255, 255, 255, 0.28);
    color: #FFFFFF;
}
QPushButton.secondary-btn:pressed {
    background-color: rgba(255, 255, 255, 0.04);
    border-color: rgba(255, 255, 255, 0.35);
    padding-top: 10px;
    padding-bottom: 6px;
}

/* Input Fields & Forms - Glass */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background-color: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 8px;
    padding: 8px 12px;
    color: #FFFFFF;
    font-size: 13px;
    outline: none;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QTextEdit:focus, QPlainTextEdit:focus {
    border: 1px solid rgba(255, 255, 255, 0.35);
    background-color: rgba(255, 255, 255, 0.07);
}

/* SpinBox arrows */
QSpinBox::up-button, QSpinBox::down-button,
QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
    background-color: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 3px;
    width: 16px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover,
QDoubleSpinBox::up-button:hover, QDoubleSpinBox::down-button:hover {
    background-color: rgba(255, 255, 255, 0.12);
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
    color: #F4F4F5;
    outline: none;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid rgba(255, 255, 255, 0.25);
    background: transparent;
}
QRadioButton::indicator:hover {
    border-color: #FFFFFF;
}
QRadioButton::indicator:checked {
    border-color: #FFFFFF;
    background-color: #FFFFFF;
}

QCheckBox {
    spacing: 8px;
    font-size: 13px;
    color: #F4F4F5;
    outline: none;
}
QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 2px solid rgba(255, 255, 255, 0.25);
    background: transparent;
}
QCheckBox::indicator:hover {
    border-color: #FFFFFF;
}
QCheckBox::indicator:checked {
    border-color: #FFFFFF;
    background-color: #FFFFFF;
}

/* Dropdown */
QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}
QComboBox QAbstractItemView {
    background-color: #0A0A0A;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 8px;
    color: #F4F4F5;
    selection-background-color: rgba(255, 255, 255, 0.15);
    selection-color: #FFFFFF;
    padding: 4px;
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

/* Minimalist Scrollbar */
QScrollBar:vertical {
    background: transparent;
    width: 6px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: rgba(255, 255, 255, 0.18);
    min-height: 24px;
    border-radius: 3px;
}
QScrollBar::handle:vertical:hover {
    background: rgba(255, 255, 255, 0.35);
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background: transparent;
    height: 6px;
    margin: 0px;
}
QScrollBar::handle:horizontal {
    background: rgba(255, 255, 255, 0.18);
    min-width: 24px;
    border-radius: 3px;
}
QScrollBar::handle:horizontal:hover {
    background: rgba(255, 255, 255, 0.35);
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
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
    border-radius: 6px;
    padding: 6px 18px;
    font-weight: 600;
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
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 6px;
    padding: 5px 8px;
    font-size: 11px;
}
"""


MODERN_LIGHT_THEME = """
/* Base Window & Global Reset - Clean Minimalist Light */

QLabel.hero-title { font-size: 24px; font-weight: 800; color: #09090B; background: transparent; }
QLabel.page-title { font-size: 20px; font-weight: 700; color: #09090B; background: transparent; }
QLabel.section-header { font-size: 14px; font-weight: 700; color: #09090B; background: transparent; }
QLabel.label-bold { font-weight: 700; color: #09090B; background: transparent; }
QLabel.label-semibold { font-weight: 600; color: #09090B; background: transparent; }
QLabel.text-muted { font-size: 12px; color: #71717A; background: transparent; }
QLabel.file-info { font-weight: 600; color: #09090B; padding: 3px 0; background: transparent; }
QFrame.options-panel, QFrame#OptionsPanel { 
    background-color: #FFFFFF; 
    border: 1px solid #E4E4E7; 
    border-radius: 14px; 
    padding: 16px; 
}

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

/* Scroll Area */
QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* Header Bar */
QFrame#Header {
    background-color: #FFFFFF;
    border-bottom: 1px solid #E4E4E7;
}

/* Category Filter Bar / Chips */
QFrame#CategoryBar {
    background-color: transparent;
    border: none;
}

QPushButton.category-chip {
    padding: 7px 18px;
    border-radius: 18px;
    border: 1px solid #E4E4E7;
    background-color: #FFFFFF;
    color: #71717A;
    font-size: 13px;
    font-weight: 600;
    outline: none;
}
QPushButton.category-chip:hover {
    background-color: #F4F4F5;
    color: #09090B;
    border-color: #D4D4D8;
}
QPushButton.category-chip:checked {
    background-color: #09090B;
    color: #FFFFFF;
    font-weight: 700;
    border: 1px solid #09090B;
}

/* Tool Cards */
QFrame.tool-card {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 14px;
}
QFrame.tool-card:hover {
    background-color: #FAFAFA;
    border: 1px solid #09090B;
}
QFrame.tool-card:pressed {
    background-color: #F4F4F5;
    border: 1px solid #27272A;
}

/* Drop Zone */
QFrame.drop-zone, QFrame#DropZone {
    background-color: #FFFFFF;
    border: 2px dashed #D4D4D8;
    border-radius: 14px;
    min-height: 135px;
}
QFrame.drop-zone:hover, QFrame#DropZone:hover {
    background-color: #F4F4F5;
    border: 2px dashed #09090B;
}
QFrame.drop-zone[dragOver="true"] {
    background-color: #F4F4F5;
    border: 2px solid #09090B;
}

QLabel.tool-title {
    font-size: 15px;
    font-weight: 700;
    color: #09090B;
    background: transparent;
}
QLabel.tool-desc {
    font-size: 12px;
    color: #71717A;
    background: transparent;
}
QLabel.tool-badge {
    font-size: 11px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 6px;
    background-color: #F4F4F5;
    color: #09090B;
    border: 1px solid #E4E4E7;
}

/* Page Card in Page Organizer */
QFrame.page-card {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 10px;
}
QFrame.page-card:hover {
    border-color: #09090B;
    background-color: #FAFAFA;
}

/* Lists & File Queues */
QListWidget, QListView, QTreeView, QTableView {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 10px;
    color: #09090B;
    padding: 6px;
    outline: none;
}
QListWidget::item {
    background-color: #FAFAFA;
    color: #09090B;
    border: 1px solid #E4E4E7;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 4px;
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

QPushButton.primary-btn {
    background-color: #09090B;
    color: #FFFFFF;
    border: 1px solid #09090B;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 13px;
    outline: none;
}
QPushButton.primary-btn:hover {
    background-color: #27272A;
    border-color: #27272A;
}
QPushButton.primary-btn:pressed {
    background-color: #3F3F46;
    padding-top: 12px;
    padding-bottom: 8px;
}
QPushButton.primary-btn:disabled {
    background-color: #E4E4E7;
    border-color: #E4E4E7;
    color: #A1A1AA;
}

QPushButton.secondary-btn {
    background-color: #FFFFFF;
    color: #09090B;
    border: 1px solid #E4E4E7;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton.secondary-btn:hover {
    background-color: #F4F4F5;
    border-color: #D4D4D8;
    color: #09090B;
}
QPushButton.secondary-btn:pressed {
    background-color: #E4E4E7;
    padding-top: 10px;
    padding-bottom: 6px;
}

/* Input Fields */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 8px;
    padding: 8px 12px;
    color: #09090B;
    font-size: 13px;
    outline: none;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QTextEdit:focus, QPlainTextEdit:focus {
    border: 1px solid #09090B;
    background-color: #FFFFFF;
}

/* SpinBox arrows */
QSpinBox::up-button, QSpinBox::down-button,
QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
    background-color: #F4F4F5;
    border: 1px solid #E4E4E7;
    border-radius: 3px;
    width: 16px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover,
QDoubleSpinBox::up-button:hover, QDoubleSpinBox::down-button:hover {
    background-color: #E4E4E7;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
    color: #09090B;
    outline: none;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid #D4D4D8;
    background: transparent;
}
QRadioButton::indicator:hover {
    border-color: #09090B;
}
QRadioButton::indicator:checked {
    border-color: #09090B;
    background-color: #09090B;
}

QCheckBox {
    spacing: 8px;
    font-size: 13px;
    color: #09090B;
    outline: none;
}
QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 2px solid #D4D4D8;
    background: transparent;
}
QCheckBox::indicator:hover {
    border-color: #09090B;
}
QCheckBox::indicator:checked {
    border-color: #09090B;
    background-color: #09090B;
}

/* Dropdown */
QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}
QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    border: 1px solid #E4E4E7;
    border-radius: 8px;
    color: #09090B;
    selection-background-color: #F4F4F5;
    selection-color: #09090B;
    padding: 4px;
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
    width: 6px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #D4D4D8;
    min-height: 24px;
    border-radius: 3px;
}
QScrollBar::handle:vertical:hover {
    background: #A1A1AA;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background: transparent;
    height: 6px;
    margin: 0px;
}
QScrollBar::handle:horizontal {
    background: #D4D4D8;
    min-width: 24px;
    border-radius: 3px;
}
QScrollBar::handle:horizontal:hover {
    background: #A1A1AA;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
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
    border-radius: 6px;
    padding: 6px 18px;
    font-weight: 600;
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
    border-radius: 6px;
    padding: 5px 8px;
    font-size: 11px;
}
"""
