"""
Theme and Stylesheets for FileHub PDF Studio
"""

MODERN_DARK_THEME = """
/* Base Window */
QMainWindow, QDialog {
    background-color: #0F172A; /* Slate 900 */
    color: #F8FAFC;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    font-size: 13px;
}

QWidget {
    color: #F8FAFC;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
}

/* ScrollArea */
QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

/* Sidebar */
QFrame#Sidebar {
    background-color: #1E293B; /* Slate 800 */
    border-right: 1px solid #334155;
}

QPushButton.nav-btn {
    text-align: left;
    padding: 10px 16px;
    border-radius: 8px;
    border: none;
    background-color: transparent;
    color: #94A3B8;
    font-size: 13px;
    font-weight: 500;
}
QPushButton.nav-btn:hover {
    background-color: #334155;
    color: #FFFFFF;
}
QPushButton.nav-btn:checked {
    background-color: #EF4444; /* PDF Red Accent */
    color: #FFFFFF;
    font-weight: 600;
}

/* Tool Cards */
QFrame.tool-card {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 12px;
}
QFrame.tool-card:hover {
    background-color: #27354A;
    border: 1px solid #EF4444;
}

/* Buttons */
QPushButton.primary-btn {
    background-color: #EF4444;
    color: #FFFFFF;
    border-radius: 8px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: 600;
    border: none;
}
QPushButton.primary-btn:hover {
    background-color: #DC2626;
}
QPushButton.primary-btn:pressed {
    background-color: #B91C1C;
}
QPushButton.primary-btn:disabled {
    background-color: #475569;
    color: #94A3B8;
}

QPushButton.secondary-btn {
    background-color: #334155;
    color: #F8FAFC;
    border-radius: 8px;
    padding: 8px 16px;
    font-size: 13px;
    font-weight: 500;
    border: 1px solid #475569;
}
QPushButton.secondary-btn:hover {
    background-color: #475569;
}
QPushButton.secondary-btn:pressed {
    background-color: #1E293B;
}

/* Drop Zone */
QFrame#DropZone {
    background-color: #1E293B;
    border: 2px dashed #475569;
    border-radius: 12px;
}
QFrame#DropZone[dragOver="true"] {
    background-color: #26334D;
    border: 2px dashed #EF4444;
}

/* Inputs */
QLineEdit, QSpinBox, QComboBox {
    background-color: #1E293B;
    border: 1px solid #475569;
    border-radius: 6px;
    padding: 8px 12px;
    color: #F8FAFC;
    font-size: 13px;
}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
    border: 1px solid #EF4444;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}
QComboBox QAbstractItemView {
    background-color: #1E293B;
    border: 1px solid #475569;
    selection-background-color: #EF4444;
    selection-color: #FFFFFF;
    color: #F8FAFC;
}

/* List Widget */
QListWidget {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 4px;
}
QListWidget::item {
    background-color: #27354A;
    border-radius: 6px;
    margin: 3px 0px;
    padding: 8px 12px;
    color: #F8FAFC;
}
QListWidget::item:selected {
    background-color: #3B4D68;
    border: 1px solid #EF4444;
}

/* Progress Bar */
QProgressBar {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 6px;
    text-align: center;
    color: #F8FAFC;
    font-weight: 600;
    height: 18px;
}
QProgressBar::chunk {
    background-color: #EF4444;
    border-radius: 5px;
}

/* ScrollBars */
QScrollBar:vertical {
    border: none;
    background: #0F172A;
    width: 8px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #334155;
    min-height: 20px;
    border-radius: 4px;
}
QScrollBar::handle:vertical:hover {
    background: #475569;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    border: none;
    background: #0F172A;
    height: 8px;
    margin: 0px;
}
QScrollBar::handle:horizontal {
    background: #334155;
    min-width: 20px;
    border-radius: 4px;
}
QScrollBar::handle:horizontal:hover {
    background: #475569;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

/* Labels */
QLabel {
    color: #F8FAFC;
}
QLabel.section-header {
    font-size: 18px;
    font-weight: 700;
    color: #F8FAFC;
}
QLabel.section-subtitle {
    font-size: 13px;
    color: #94A3B8;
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

QScrollArea {
    border: none;
    background-color: transparent;
}
QScrollArea > QWidget > QWidget {
    background-color: transparent;
}

QFrame#Sidebar {
    background-color: #F1F5F9;
    border-right: 1px solid #E2E8F0;
}

QPushButton[class="nav-btn"] {
    background-color: transparent;
    color: #475569;
    font-size: 13px;
    font-weight: 600;
    text-align: left;
    padding: 10px 16px;
    border: none;
    border-radius: 8px;
}
QPushButton[class="nav-btn"]:hover {
    background-color: #E2E8F0;
    color: #0F172A;
}
QPushButton[class="nav-btn"]:checked {
    background-color: #E0E7FF;
    color: #4338CA;
    font-weight: 700;
}

QPushButton[class="primary-btn"] {
    background-color: #4F46E5;
    color: #FFFFFF;
    font-size: 14px;
    font-weight: 700;
    padding: 10px 24px;
    border: none;
    border-radius: 8px;
}
QPushButton[class="primary-btn"]:hover {
    background-color: #4338CA;
}
QPushButton[class="primary-btn"]:pressed {
    background-color: #3730A3;
}
QPushButton[class="primary-btn"]:disabled {
    background-color: #CBD5E1;
    color: #94A3B8;
}

QPushButton[class="secondary-btn"] {
    background-color: #E2E8F0;
    color: #1E293B;
    font-size: 13px;
    font-weight: 600;
    padding: 8px 16px;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
}
QPushButton[class="secondary-btn"]:hover {
    background-color: #CBD5E1;
    color: #0F172A;
}

QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    background-color: #FFFFFF;
    color: #0F172A;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 13px;
}
QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
    border: 1px solid #6366F1;
}

QProgressBar {
    background-color: #E2E8F0;
    border: none;
    border-radius: 4px;
    height: 8px;
    text-align: center;
    color: transparent;
}
QProgressBar::chunk {
    background-color: #4F46E5;
    border-radius: 4px;
}
"""
