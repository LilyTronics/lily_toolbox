"""
Reads and stores the application config data.
"""

from PySide6.QtCore import QSettings

import src.app_data as AppData


class AppConfig:

    def __init__(self):
        self._settings = QSettings(AppData.COMPANY, AppData.EXE_NAME)

    ##########
    # Public #
    ##########

    def get_window_size(self):
        width = self._settings.value('window_width', -1, type=int)
        height = self._settings.value('window_height', -1, type=int)
        return width, height

    def set_window_size(self, width, height):
        self._settings.setValue('window_width', width)
        self._settings.setValue('window_height', height)
