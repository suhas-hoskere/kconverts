"""
FileHub PDF Studio - Main Launcher
Run this script to launch the desktop application:
    python run.py
"""
import sys
import os

# Add current workspace directory to sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from src.ui.main_window import MainWindow


def main():
    # Enable high-DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    from src.ui.theme import LiquidGlassProxyStyle
    app.setStyle(LiquidGlassProxyStyle("Fusion"))
    app.setApplicationName("FileHub PDF Studio")
    app.setOrganizationName("FileHub")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
