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

    def store_window_size(self, width, height):
        self._settings.setValue('window_width', width)
        self._settings.setValue('window_height', height)

    def get_window_position(self):
        x = self._settings.value("window_x", -1, type=int)
        y = self._settings.value("window_y", -1, type=int)
        return x, y

    def store_window_position(self, x, y):
        self._settings.setValue('window_x', x)
        self._settings.setValue('window_y', y)

    def get_window_maximized(self):
        return self._settings.value("window_maximized", False, type=bool)

    def store_window_maximized(self, is_maximized):
        self._settings.setValue("window_maximized", is_maximized)
