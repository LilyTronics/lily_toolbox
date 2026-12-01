"""
Application data.
"""

import sys

from pathlib import Path


COMPANY = 'LilyTronics'
EXE_NAME = 'LilyToolbox'
APP_NAME = 'Lily Toolbox'
APP_VERSION = '1.3.0'

# When run as python code in VS code
APP_PATH = Path(__file__).parent.parent
ICON_PATH = APP_PATH / 'src' /  'app.ico'

if getattr(sys, 'frozen', False):
    # Override in case the app is run as executable
    APP_PATH = Path(sys.executable).parent
    ICON_PATH = APP_PATH / 'lib' /  'app.ico'
    # Add app path and parent to pyhon so dynamic imports work
    sys.path.insert(0, str(APP_PATH))
    sys.path.insert(1, str(APP_PATH.parent))

TOOLS_PATH = APP_PATH / 'tools'
USER_CONFIG = APP_PATH / 'user_config.json'


if __name__ == '__main__':

    print('Application path:', APP_PATH)
    print('Tools path      :', TOOLS_PATH)
