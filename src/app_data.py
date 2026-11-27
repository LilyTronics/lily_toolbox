"""
Application data.
"""

import sys

from pathlib import Path


COMPANY = 'LilyTronics'
EXE_NAME = 'LilyToolbox'
APP_NAME = 'Lily Toolbox'
APP_VERSION = '1.0.0'

APP_PATH = Path(__file__).parent.parent
ICON_PATH = APP_PATH / 'src' /  'app.ico'
if getattr(sys, 'frozen', False):
    APP_PATH = Path(sys.executable).parent
    ICON_PATH = APP_PATH / 'lib' /  'app.ico'
    sys.path.insert(0, str(APP_PATH))
TOOLS_PATH = APP_PATH / 'tools'


if __name__ == '__main__':

    print('Application path:', APP_PATH)
    print('Tools path      :', TOOLS_PATH)
