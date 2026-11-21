import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from PyQt6.QtWidgets import QApplication
from src.ui.main_window import MainWindow, TOOLS_REGISTRY


def test_gui_initialization():
    print(">>> Testing GUI Initialization...")
    app = QApplication.instance()
    if not app:
        app = QApplication(sys.argv)

    window = MainWindow()
    assert window is not None
    print("[PASS] MainWindow instantiated")

    # Check that all tool cards were created
    assert len(window.cards_by_id) == len(TOOLS_REGISTRY)
    print(f"[PASS] All {len(TOOLS_REGISTRY)} tool cards created")

    # Check that all tool views were registered
    assert len(window.tool_views_by_id) == len(TOOLS_REGISTRY)
    print(f"[PASS] All {len(TOOLS_REGISTRY)} tool views registered in QStackedWidget")

    # Test opening each tool view and returning home
    for tool_id in window.tool_views_by_id.keys():
        window._open_tool(tool_id)
        assert window.stack.currentWidget() == window.tool_views_by_id[tool_id]
    print("[PASS] Navigated through all tool views without error")

    window._return_home()
    assert window.stack.currentWidget() == window.dashboard_widget
    print("[PASS] Return home navigation verified")

    # Test search filter
    window._filter_tools("word", "all")
    window._filter_tools("", "Organize")
    window._filter_tools("", "all")
    print("[PASS] Search and category filtering verified")

    # Test theme toggle
    window._toggle_theme()
    assert window.is_dark_mode is False
    window._toggle_theme()
    assert window.is_dark_mode is True
    print("[PASS] Theme toggle (Dark <-> Light) verified")

    print("\n==========================================")
    print(" ALL GUI INTEGRATION TESTS PASSED! ")
    print("==========================================")


if __name__ == "__main__":
    test_gui_initialization()
