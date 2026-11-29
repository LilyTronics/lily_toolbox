"""
Page view for messages
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget


class ViewMessage(QWidget):

    def __init__(self, message):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        label = QLabel(message)
        label.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        label.setStyleSheet('font-size: 16px;')
        layout.addWidget(label)


if __name__ == '__main__':

    import sys

    from PySide6.QtWidgets import QApplication


    app = QApplication(sys.argv)
    widget = ViewMessage('This is a test message.\n\nThe widget is running standalone.')
    widget.resize(600, 400)
    widget.show()
    sys.exit(app.exec())
