"""
Theme and Stylesheets for FileHub PDF Studio
Calibrated to clean, modern desktop standards (Linear / Raycast / macOS style).
No purple/violet tones. Pure neutral slates, crisp sky-blue accents, zero focus artifacts.
"""

MODERN_DARK_THEME = """
/* Base Window & Global Reset */

/* Typography & Container Classes */
QLabel.hero-title { font-size: 24px; font-weight: 800; color: #F8FAFC; background: transparent; }
QLabel.page-title { font-size: 20px; font-weight: 700; color: #F8FAFC; background: transparent; }
QLabel.section-header { font-size: 14px; font-weight: 700; color: #F8FAFC; background: transparent; }
QLabel.label-bold { font-weight: 700; color: #F8FAFC; background: transparent; }
QLabel.label-semibold { font-weight: 600; color: #F8FAFC; background: transparent; }
QLabel.text-muted { font-size: 12px; color: #94A3B8; background: transparent; }
QLabel.file-info { font-weight: 600; color: #38BDF8; padding: 3px 0; background: transparent; }
QFrame.options-panel, QFrame#OptionsPanel { background-color: #162032; border: 1px solid #1E293B; border-radius: 12px; padding: 16px; }

* {
    outline: none;
}

QMainWindow, QDialog {
    background-color: #0A0E17;
    color: #F8FAFC;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    font-size: 13px;
}

QWidget {
    color: #F8FAFC;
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
    background-color: #0F172A;
    border-bottom: 1px solid #1E293B;
}

/* Category Filter Bar / Chips */
QFrame#CategoryBar {
    background-color: transparent;
    border: none;
}

QPushButton.category-chip {
    padding: 7px 18px;
    border-radius: 18px;
    border: 1px solid #1E293B;
    background-color: #0F172A;
    color: #94A3B8;
    font-size: 13px;
    font-weight: 600;
    outline: none;
}
QPushButton.category-chip:hover {
    background-color: #1E293B;
    color: #F8FAFC;
    border-color: #334155;
}
QPushButton.category-chip:checked {
    background-color: #0284C7;
    color: #FFFFFF;
    font-weight: 700;
    border: 1px solid #38BDF8;
}

/* Tool Cards */
QFrame.tool-card {
    background-color: #0F172A;
    border: 1px solid #1E293B;
    border-radius: 12px;
}
QFrame.tool-card:hover {
    background-color: #162032;
    border: 1px solid #0284C7;
}
QFrame.tool-card:pressed {
    background-color: #0B1120;
    border: 1px solid #0369A1;
}

/* Drop Zone */
QFrame.drop-zone, QFrame#DropZone {
    background-color: #0F172A;
    border: 2px dashed #334155;
    border-radius: 14px;
    min-height: 135px;
}
QFrame.drop-zone:hover, QFrame#DropZone:hover {
    background-color: #131E33;
    border: 2px dashed #0284C7;
}
QFrame.drop-zone[dragOver="true"] {
    background-color: #162540;
    border: 2px solid #38BDF8;
}

QLabel.tool-title {
    font-size: 15px;
    font-weight: 700;
    color: #F8FAFC;
    background: transparent;
}
QLabel.tool-desc {
    font-size: 12px;
    color: #94A3B8;
    background: transparent;
}
QLabel.tool-badge {
    font-size: 11px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 6px;
    background-color: #1E293B;
    color: #38BDF8;
    border: 1px solid #334155;
}

/* Page Card in Page Organizer */
QFrame.page-card {
    background-color: #0F172A;
    border: 1px solid #1E293B;
    border-radius: 10px;
}
QFrame.page-card:hover {
    border-color: #0284C7;
    background-color: #131E33;
}

/* Lists & File Queues */
QListWidget, QListView, QTreeView, QTableView {
    background-color: #0F172A;
    border: 1px solid #1E293B;
    border-radius: 8px;
    color: #F8FAFC;
    padding: 6px;
    outline: none;
}
QListWidget::item {
    background-color: #162032;
    color: #F8FAFC;
    border: 1px solid #1E293B;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 4px;
    font-size: 13px;
}
QListWidget::item:hover {
    background-color: #1E293B;
    border-color: #0284C7;
    color: #FFFFFF;
}
QListWidget::item:selected {
    background-color: #0284C7;
    border-color: #38BDF8;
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
    background-color: #0284C7;
    color: #FFFFFF;
    border: 1px solid #0369A1;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 13px;
    outline: none;
}
QPushButton.primary-btn:hover {
    background-color: #0369A1;
    border-color: #38BDF8;
}
QPushButton.primary-btn:pressed {
    background-color: #075985;
    padding-top: 12px;
    padding-bottom: 8px;
}
QPushButton.primary-btn:disabled {
    background-color: #1E293B;
    border-color: #1E293B;
    color: #64748B;
}

QPushButton.secondary-btn {
    background-color: #1E293B;
    color: #F8FAFC;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton.secondary-btn:hover {
    background-color: #334155;
    border-color: #0284C7;
    color: #38BDF8;
}
QPushButton.secondary-btn:pressed {
    background-color: #0F172A;
    border-color: #0284C7;
    padding-top: 10px;
    padding-bottom: 6px;
}

/* Input Fields & Forms */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background-color: #0B1120;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 8px 12px;
    color: #F8FAFC;
    font-size: 13px;
    outline: none;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QTextEdit:focus, QPlainTextEdit:focus {
    border: 1px solid #38BDF8;
    background-color: #0F172A;
}

/* SpinBox arrows */
QSpinBox::up-button, QSpinBox::down-button,
QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 3px;
    width: 16px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover,
QDoubleSpinBox::up-button:hover, QDoubleSpinBox::down-button:hover {
    background-color: #334155;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
    color: #F8FAFC;
    outline: none;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid #475569;
    background: transparent;
}
QRadioButton::indicator:hover {
    border-color: #38BDF8;
}
QRadioButton::indicator:checked {
    border-color: #38BDF8;
    background-color: #38BDF8;
}

QCheckBox {
    spacing: 8px;
    font-size: 13px;
    color: #F8FAFC;
    outline: none;
}
QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 2px solid #475569;
    background: transparent;
}
QCheckBox::indicator:hover {
    border-color: #38BDF8;
}
QCheckBox::indicator:checked {
    border-color: #38BDF8;
    background-color: #38BDF8;
}

/* Dropdown */
QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}
QComboBox QAbstractItemView {
    background-color: #0F172A;
    border: 1px solid #334155;
    border-radius: 8px;
    color: #F8FAFC;
    selection-background-color: #1E293B;
    selection-color: #38BDF8;
    padding: 4px;
}

/* Progress Bar */
QProgressBar {
    background-color: #1E293B;
    border: none;
    border-radius: 6px;
    height: 10px;
    text-align: center;
    color: #F8FAFC;
    font-size: 10px;
    font-weight: 700;
}
QProgressBar::chunk {
    background-color: #0284C7;
    border-radius: 6px;
}

/* Minimalist Scrollbar */
QScrollBar:vertical {
    background: transparent;
    width: 6px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #334155;
    min-height: 24px;
    border-radius: 3px;
}
QScrollBar::handle:vertical:hover {
    background: #475569;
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
    background: #334155;
    min-width: 24px;
    border-radius: 3px;
}
QScrollBar::handle:horizontal:hover {
    background: #475569;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

/* Dialogs & MessageBoxes */
QDialog, QMessageBox {
    background-color: #0F172A;
    color: #F8FAFC;
}
QMessageBox QLabel {
    color: #F8FAFC;
    font-size: 13px;
}
QMessageBox QPushButton {
    background-color: #0284C7;
    color: #FFFFFF;
    border: 1px solid #0369A1;
    border-radius: 6px;
    padding: 6px 18px;
    font-weight: 600;
    outline: none;
    min-width: 70px;
}
QMessageBox QPushButton:hover {
    background-color: #0369A1;
}

/* ToolTip */
QToolTip {
    background-color: #0F172A;
    color: #F8FAFC;
    border: 1px solid #334155;
    border-radius: 6px;
    padding: 5px 8px;
    font-size: 11px;
}
"""


MODERN_LIGHT_THEME = """
/* Base Window & Global Reset */

/* Typography & Container Classes */
QLabel.hero-title { font-size: 24px; font-weight: 800; color: #0F172A; background: transparent; }
QLabel.page-title { font-size: 20px; font-weight: 700; color: #0F172A; background: transparent; }
QLabel.section-header { font-size: 14px; font-weight: 700; color: #0F172A; background: transparent; }
QLabel.label-bold { font-weight: 700; color: #0F172A; background: transparent; }
QLabel.label-semibold { font-weight: 600; color: #0F172A; background: transparent; }
QLabel.text-muted { font-size: 12px; color: #64748B; background: transparent; }
QLabel.file-info { font-weight: 600; color: #0284C7; padding: 3px 0; background: transparent; }
QFrame.options-panel, QFrame#OptionsPanel { background-color: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 12px; padding: 16px; }

* {
    outline: none;
}

QMainWindow, QDialog {
    background-color: #F8FAFC;
    color: #0F172A;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    font-size: 13px;
}

QWidget {
    color: #0F172A;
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
    border-bottom: 1px solid #E2E8F0;
}

/* Category Filter Bar / Chips */
QFrame#CategoryBar {
    background-color: transparent;
    border: none;
}

QPushButton.category-chip {
    padding: 7px 18px;
    border-radius: 18px;
    border: 1px solid #E2E8F0;
    background-color: #FFFFFF;
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
    outline: none;
}
QPushButton.category-chip:hover {
    background-color: #F1F5F9;
    color: #0F172A;
    border-color: #CBD5E1;
}
QPushButton.category-chip:checked {
    background-color: #0284C7;
    color: #FFFFFF;
    font-weight: 700;
    border: 1px solid #0369A1;
}

/* Tool Cards */
QFrame.tool-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}
QFrame.tool-card:hover {
    background-color: #F8FAFC;
    border: 1px solid #0284C7;
}
QFrame.tool-card:pressed {
    background-color: #F1F5F9;
    border: 1px solid #0369A1;
}

/* Drop Zone */
QFrame.drop-zone, QFrame#DropZone {
    background-color: #FFFFFF;
    border: 2px dashed #CBD5E1;
    border-radius: 14px;
    min-height: 135px;
}
QFrame.drop-zone:hover, QFrame#DropZone:hover {
    background-color: #F0F9FF;
    border: 2px dashed #0284C7;
}
QFrame.drop-zone[dragOver="true"] {
    background-color: #E0F2FE;
    border: 2px solid #0284C7;
}

QLabel.tool-title {
    font-size: 15px;
    font-weight: 700;
    color: #0F172A;
    background: transparent;
}
QLabel.tool-desc {
    font-size: 12px;
    color: #64748B;
    background: transparent;
}
QLabel.tool-badge {
    font-size: 11px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 6px;
    background-color: #E0F2FE;
    color: #0369A1;
    border: 1px solid #BAE6FD;
}

/* Page Card in Page Organizer */
QFrame.page-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}
QFrame.page-card:hover {
    border-color: #0284C7;
    background-color: #F8FAFC;
}

/* Lists & File Queues */
QListWidget, QListView, QTreeView, QTableView {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    color: #0F172A;
    padding: 6px;
    outline: none;
}
QListWidget::item {
    background-color: #F8FAFC;
    color: #0F172A;
    border: 1px solid #E2E8F0;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 4px;
    font-size: 13px;
}
QListWidget::item:hover {
    background-color: #F1F5F9;
    border-color: #0284C7;
}
QListWidget::item:selected {
    background-color: #0284C7;
    border-color: #0369A1;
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
    background-color: #0284C7;
    color: #FFFFFF;
    border: 1px solid #0369A1;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 13px;
    outline: none;
}
QPushButton.primary-btn:hover {
    background-color: #0369A1;
    border-color: #0284C7;
}
QPushButton.primary-btn:pressed {
    background-color: #075985;
    padding-top: 12px;
    padding-bottom: 8px;
}
QPushButton.primary-btn:disabled {
    background-color: #E2E8F0;
    border-color: #E2E8F0;
    color: #94A3B8;
}

QPushButton.secondary-btn {
    background-color: #F1F5F9;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    outline: none;
}
QPushButton.secondary-btn:hover {
    background-color: #E2E8F0;
    border-color: #0284C7;
    color: #0284C7;
}
QPushButton.secondary-btn:pressed {
    background-color: #CBD5E1;
    border-color: #0284C7;
    padding-top: 10px;
    padding-bottom: 6px;
}

/* Input Fields */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox, QTextEdit, QPlainTextEdit {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    padding: 8px 12px;
    color: #0F172A;
    font-size: 13px;
    outline: none;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus, QTextEdit:focus, QPlainTextEdit:focus {
    border: 1px solid #0284C7;
    background-color: #F8FAFC;
}

/* SpinBox arrows */
QSpinBox::up-button, QSpinBox::down-button,
QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
    background-color: #F1F5F9;
    border: 1px solid #CBD5E1;
    border-radius: 3px;
    width: 16px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover,
QDoubleSpinBox::up-button:hover, QDoubleSpinBox::down-button:hover {
    background-color: #E2E8F0;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
    color: #0F172A;
    outline: none;
}
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border-radius: 8px;
    border: 2px solid #CBD5E1;
    background: transparent;
}
QRadioButton::indicator:hover {
    border-color: #0284C7;
}
QRadioButton::indicator:checked {
    border-color: #0284C7;
    background-color: #0284C7;
}

QCheckBox {
    spacing: 8px;
    font-size: 13px;
    color: #0F172A;
    outline: none;
}
QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border-radius: 4px;
    border: 2px solid #CBD5E1;
    background: transparent;
}
QCheckBox::indicator:hover {
    border-color: #0284C7;
}
QCheckBox::indicator:checked {
    border-color: #0284C7;
    background-color: #0284C7;
}

/* Dropdown */
QComboBox::drop-down {
    border: none;
    padding-right: 10px;
}
QComboBox QAbstractItemView {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    color: #0F172A;
    selection-background-color: #F1F5F9;
    selection-color: #0284C7;
    padding: 4px;
}

/* Progress Bar */
QProgressBar {
    background-color: #E2E8F0;
    border: none;
    border-radius: 6px;
    height: 10px;
    text-align: center;
    color: #0F172A;
    font-size: 10px;
    font-weight: 700;
}
QProgressBar::chunk {
    background-color: #0284C7;
    border-radius: 6px;
}

/* Minimalist Scrollbar */
QScrollBar:vertical {
    background: transparent;
    width: 6px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #CBD5E1;
    min-height: 24px;
    border-radius: 3px;
}
QScrollBar::handle:vertical:hover {
    background: #94A3B8;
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
    background: #CBD5E1;
    min-width: 24px;
    border-radius: 3px;
}
QScrollBar::handle:horizontal:hover {
    background: #94A3B8;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

/* Dialogs & MessageBoxes */
QDialog, QMessageBox {
    background-color: #FFFFFF;
    color: #0F172A;
}
QMessageBox QLabel {
    color: #0F172A;
    font-size: 13px;
}
QMessageBox QPushButton {
    background-color: #0284C7;
    color: #FFFFFF;
    border: 1px solid #0369A1;
    border-radius: 6px;
    padding: 6px 18px;
    font-weight: 600;
    outline: none;
    min-width: 70px;
}
QMessageBox QPushButton:hover {
    background-color: #0369A1;
}

/* ToolTip */
QToolTip {
    background-color: #FFFFFF;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 5px 8px;
    font-size: 11px;
}
"""
