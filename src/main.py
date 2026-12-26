"""
Run the toolbox.
"""

import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

import src.app_data as AppData

from src.app_style import APP_STYLES
from src.user_config import UserConfig
from src.view_main import MainWindow

from src.common.common import Common


def run_toolbox():
    uc = UserConfig()
    app = QApplication(sys.argv)
    app.setOrganizationName(AppData.COMPANY)
    app.setApplicationName(AppData.EXE_NAME)
    icon = QIcon(str(AppData.ICON_PATH))
    app.setWindowIcon(icon)
    app.setStyleSheet(APP_STYLES)
    app.common = Common

    window = MainWindow(f'{uc.get_app_name()} V{AppData.APP_VERSION}')
    window.setWindowIcon(icon)
    window.show()

    sys.exit(app.exec())


if __name__ == '__main__':

    run_toolbox()
