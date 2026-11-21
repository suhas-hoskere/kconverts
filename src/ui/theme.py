"""
Theme and Stylesheets for FileHub PDF Studio
Calibrated to Google Stitch & Linear design specifications.
Enforces micro-interactions, tactile click feedback, and fluid transitions.
"""

MODERN_DARK_THEME = """
/* Base Window */
QMainWindow, QDialog {
    background-color: #090D16;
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
    background-color: #0B1120;
    border-bottom: 1px solid #1E293B;
}

/* Sidebar */
QFrame#Sidebar {
    background-color: #0B1120;
    border-right: 1px solid #1E293B;
}

QPushButton.nav-btn {
    text-align: left;
    padding: 10px 14px;
    border-radius: 8px;
    border: none;
    background-color: transparent;
    color: #94A3B8;
    font-size: 13px;
    font-weight: 500;
}
QPushButton.nav-btn:hover {
    background-color: #1E293B;
    color: #F8FAFC;
}
QPushButton.nav-btn:pressed {
    background-color: #090D16;
    color: #38BDF8;
    padding-left: 17px;
}
QPushButton.nav-btn:checked {
    background-color: #1E293B;
    color: #38BDF8;
    font-weight: 700;
    border-left: 3px solid #38BDF8;
}

/* Tool Cards */
QFrame.tool-card {
    background-color: #0F172A;
    border: 1px solid #1E293B;
    border-radius: 12px;
}
QFrame.tool-card:hover {
    background-color: #1E293B;
    border: 1px solid #38BDF8;
}
QFrame.tool-card:pressed {
    background-color: #090D16;
    border: 1px solid #0284C7;
}

/* Drop Zone */
QFrame.drop-zone, QFrame#DropZone {
    background-color: #0F172A;
    border: 2px dashed #334155;
    border-radius: 14px;
}
QFrame.drop-zone:hover, QFrame#DropZone:hover {
    background-color: #131D33;
    border: 2px dashed #38BDF8;
}
QFrame.drop-zone[dragOver="true"] {
    background-color: #1E293B;
    border: 2px solid #38BDF8;
}

QLabel.tool-title {
    font-size: 14px;
    font-weight: 700;
    color: #F8FAFC;
    background: transparent;
}
QLabel.tool-desc {
    font-size: 12px;
    color: #94A3B8;
    background: transparent;
    line-height: 1.3;
}
QLabel.tool-badge {
    font-size: 10px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 4px;
    background-color: #1E293B;
    color: #38BDF8;
}

/* Action Buttons (Tactile click feedback) */
QPushButton.primary-btn {
    background-color: #0284C7;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 13px;
}
QPushButton.primary-btn:hover {
    background-color: #0369A1;
}
QPushButton.primary-btn:pressed {
    background-color: #075985;
    padding-top: 12px;
    padding-bottom: 8px;
}
QPushButton.primary-btn:disabled {
    background-color: #1E293B;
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
}
QPushButton.secondary-btn:hover {
    background-color: #334155;
    border-color: #475569;
    color: #38BDF8;
}
QPushButton.secondary-btn:pressed {
    background-color: #0F172A;
    border-color: #0284C7;
    padding-top: 10px;
    padding-bottom: 6px;
}

/* Input Fields & Forms */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    background-color: #0B1120;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 8px 12px;
    color: #F8FAFC;
    font-size: 13px;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
    border: 1px solid #38BDF8;
    background-color: #0F172A;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
    color: #F8FAFC;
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
    background-color: #38BDF8;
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
"""


MODERN_LIGHT_THEME = """
/* Base Window */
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

/* Sidebar */
QFrame#Sidebar {
    background-color: #F1F5F9;
    border-right: 1px solid #E2E8F0;
}

QPushButton.nav-btn {
    text-align: left;
    padding: 10px 14px;
    border-radius: 8px;
    border: none;
    background-color: transparent;
    color: #475569;
    font-size: 13px;
    font-weight: 500;
}
QPushButton.nav-btn:hover {
    background-color: #E2E8F0;
    color: #0F172A;
}
QPushButton.nav-btn:pressed {
    background-color: #CBD5E1;
    color: #0284C7;
    padding-left: 17px;
}
QPushButton.nav-btn:checked {
    background-color: #FFFFFF;
    color: #0284C7;
    font-weight: 700;
    border-left: 3px solid #0284C7;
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
}
QFrame.drop-zone:hover, QFrame#DropZone:hover {
    background-color: #F8FAFC;
    border: 2px dashed #0284C7;
}
QFrame.drop-zone[dragOver="true"] {
    background-color: #F1F5F9;
    border: 2px solid #0284C7;
}

QLabel.tool-title {
    font-size: 14px;
    font-weight: 700;
    color: #0F172A;
    background: transparent;
}
QLabel.tool-desc {
    font-size: 12px;
    color: #64748B;
    background: transparent;
    line-height: 1.3;
}
QLabel.tool-badge {
    font-size: 10px;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 4px;
    background-color: #E0F2FE;
    color: #0369A1;
}

/* Action Buttons (Tactile click feedback) */
QPushButton.primary-btn {
    background-color: #0284C7;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 13px;
}
QPushButton.primary-btn:hover {
    background-color: #0369A1;
}
QPushButton.primary-btn:pressed {
    background-color: #075985;
    padding-top: 12px;
    padding-bottom: 8px;
}
QPushButton.primary-btn:disabled {
    background-color: #E2E8F0;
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
}
QPushButton.secondary-btn:hover {
    background-color: #E2E8F0;
    border-color: #94A3B8;
    color: #0284C7;
}
QPushButton.secondary-btn:pressed {
    background-color: #CBD5E1;
    border-color: #0284C7;
    padding-top: 10px;
    padding-bottom: 6px;
}

/* Input Fields */
QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    padding: 8px 12px;
    color: #0F172A;
    font-size: 13px;
}
QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
    border: 1px solid #0284C7;
    background-color: #F8FAFC;
}

/* Radios and Checkboxes */
QRadioButton {
    spacing: 8px;
    font-size: 13px;
    color: #0F172A;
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
"""
