from PyQt6.QtWidgets import QPushButton, QStyleOptionButton, QStylePainter, QStyle
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor


class GlassButton(QPushButton):
    """
    A QPushButton subclass that natively renders authentic Liquid Glass styling
    while permanently suppressing Qt's dotted focus rectangle artifacts.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

    def paintEvent(self, event):
        opt = QStyleOptionButton()
        self.initStyleOption(opt)
        # Permanently eliminate the dotted focus rect state
        opt.state &= ~QStyle.StateFlag.State_HasFocus
        p = QStylePainter(self)
        p.drawControl(QStyle.ControlElement.CE_PushButtonBevel, opt)
        p.drawControl(QStyle.ControlElement.CE_PushButtonLabel, opt)
