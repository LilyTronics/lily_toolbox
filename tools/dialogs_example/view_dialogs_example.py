"""
View for dialogs example.
"""

import json

from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QSizePolicy

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget


class ViewDialogsExample(QWidget):

    def __init__(self):
        super().__init__()

        # Access the app common components
        self._common = QApplication.instance().common

        label = QLabel('Select some options:')
        label.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

        self._lst_options = self._common.check_list_box()
        self._lst_options.setFixedWidth(200)
        self._lst_options.setFixedHeight(320)
        self._lst_options.add_list_items(
            [ f'Option {i}' for i in range(1, 11) ]
        )

        btn_save = QPushButton('Save options')
        btn_save.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        btn_save.clicked.connect(self._btn_save_click)

        btn_load = QPushButton('Load options')
        btn_load.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        btn_load.clicked.connect(self._btn_load_click)

        hlayout = QHBoxLayout()
        hlayout.setContentsMargins(*([self._common.gui_sizes.BOX_SPACING] * 4))
        hlayout.addWidget(btn_save)
        hlayout.addWidget(btn_load)

        widget = QWidget()
        widget.setLayout(hlayout)

        vlayout = QVBoxLayout(self)
        vlayout.setContentsMargins(*([self._common.gui_sizes.BOX_SPACING] * 4))
        vlayout.addWidget(label)
        vlayout.addWidget(self._lst_options)
        vlayout.addWidget(widget, alignment=Qt.AlignLeft | Qt.AlignTop)

    def _btn_save_click(self):
        try:
            options = self._lst_options.get_checked_strings()
            filename = self._common.dialogs.show_save_file_dialog(
                self, 'Save options', file_filter='JSON files (*.json)', default_extension='json'
            )
            if filename is not None:
                with open(filename, 'w', encoding='utf-8') as fp:
                    json.dump({'options': options}, fp, indent=2)
        except Exception as e:
            self._common.dialogs.show_message_box(
                self,
                'warning',
                'Save options',
                f'Error saving options:\n{str(e)}'
            )

    def _btn_load_click(self):
        try:
            filename = self._common.dialogs.show_open_file_dialog(
                self, 'Load options', file_filter='JSON files (*.json)'
            )
            if filename is not None:
                data = []
                with open(filename, 'r', encoding='utf-8') as fp:
                    data = json.load(fp)
                self._lst_options.set_checked_strings(data['options'])
        except Exception as e:
            self._common.dialogs.show_message_box(
                self,
                'warning',
                'Load options',
                f'Error loading options:\n{str(e)}'
            )


if __name__ == '__main__':

    from tools.test_tool import run_tool

    run_tool(ViewDialogsExample)
