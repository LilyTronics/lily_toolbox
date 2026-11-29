"""
View for template tool.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget


class ViewTemplate(QWidget):

    def __init__(self):
        super().__init__()

        # Layout depends on tool, define your layout here
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        label = QLabel('Template tool')
        label.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        label.setStyleSheet('font-size: 16px;')
        layout.addWidget(label)


if __name__ == '__main__':

    import sys

    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    widget = ViewTemplate()
    widget.resize(600, 400)
    widget.show()

    sys.exit(app.exec())
