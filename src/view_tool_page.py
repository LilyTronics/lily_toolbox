"""
Container for the tool view.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget


class ViewToolPage(QWidget):

    _SPACING = 5

    def __init__(self, title, tool_view):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        label = QLabel(title)
        label.setObjectName('titlebar')
        label.setStyleSheet(f'padding: {self._SPACING}px;')

        tool_view.setObjectName('toolview')
        tool_view.setAttribute(Qt.WA_StyledBackground, True)
        tool_view.setContentsMargins(*([self._SPACING] * 4))

        layout.addWidget(label, stretch=0)
        layout.addWidget(tool_view, stretch=1)


if __name__ == '__main__':

    import sys

    from PySide6.QtWidgets import QApplication

    from src.app_style import APP_STYLES
    from src.view_message import ViewMessage


    app = QApplication(sys.argv)
    app.setStyleSheet(APP_STYLES)

    test_title = 'This is the message view'
    test_view = ViewMessage('This is a test message.\n\nThe widget is running standalone.')

    widget = ViewToolPage(test_title, test_view)
    widget.resize(600, 400)
    widget.show()

    sys.exit(app.exec())
