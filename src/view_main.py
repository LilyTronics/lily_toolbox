"""
Main view for the toolbox.
"""

from PySide6.QtCore import Qt
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QFrame
from PySide6.QtWidgets import QHBoxLayout
from PySide6.QtWidgets import QMainWindow
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QScrollArea
from PySide6.QtWidgets import QStackedWidget
from PySide6.QtWidgets import QStyle
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtWidgets import QWidget

from src.app_config import AppConfig
from src.tool_registry import ToolsRegistry
from src.user_config import UserConfig
from src.view_message import ViewMessage
from src.view_tool_page import ViewToolPage

import src.app_data as AppData


class MainWindow(QMainWindow):

    _MIN_SIZE = (900, 600)

    def __init__(self, title):
        super().__init__()
        self.setWindowTitle(title)
        self.setMinimumSize(*self._MIN_SIZE)

        app = QApplication.instance()
        self._box_spacing = app.common.gui_sizes.BOX_SPACING

        # Get user config
        uc = UserConfig()
        self._icon_size = uc.get_icon_size()
        self._button_size = self._icon_size + 2 * self._box_spacing
        self._sidebar_width = self._button_size + 2 * self._box_spacing

        # Restore window settings
        config = AppConfig()
        size = config.get_window_size()
        if -1 not in size:
            self.resize(*size)
        pos = config.get_window_position()
        if -1 not in pos:
            self.move(*pos)
        if config.get_window_maximized():
            self.showMaximized()

        # Build layout
        self._buttons = []
        self._stack = QStackedWidget()

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(*([self._box_spacing] * 4))
        main_layout.setSpacing(self._box_spacing)
        main_layout.addWidget(self._create_sidebar())
        main_layout.addWidget(self._stack)

        # Load tools
        try:
            # Load tools, if fail, show error page
            tr = ToolsRegistry()
            tools = tr.get_tools()
            if len(tools) == 0:
                raise Exception(f'No tools found in folder: {AppData.TOOLS_PATH}')
            self._load_tools(tools)
        except Exception as e:
            self._stack.addWidget(ViewMessage(str(e)))

        # Default to first page
        self._select_page(0)

    ###########
    # Private #
    ###########

    def _create_sidebar(self):
        sidebar = QFrame()
        sidebar.setFixedWidth(self._sidebar_width)
        sidebar.setObjectName('sidebar')

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setFrameShape(QFrame.NoFrame)

        scroll_content = QWidget()
        scroll_content.setObjectName('scrollContent')

        self._sidebar_buttons_layout = QVBoxLayout(scroll_content)
        self._sidebar_buttons_layout.setContentsMargins(*([self._box_spacing] * 4))
        self._sidebar_buttons_layout.setSpacing(self._box_spacing)

        scroll_area.setWidget(scroll_content)

        sidebar_layout.addWidget(scroll_area)

        return sidebar

    def _load_icon(self, icon_path):
        full_path = icon_path / 'icon.png'
        if full_path.is_file():
            return QIcon(str(full_path))
        return self.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxQuestion)

    def _load_tools(self, tools):
        for tool in tools:
            self._stack.addWidget(ViewToolPage(tool.NAME, tool.VIEW()))
            index = self._stack.count() - 1
            button = QPushButton()
            button.setObjectName('toolbutton')
            button.setToolTip(tool.NAME)
            button.setFixedSize(self._button_size, self._button_size)
            button.setIcon(self._load_icon(tool.PATH))
            button.setIconSize(QSize(self._icon_size, self._icon_size))
            button.clicked.connect(lambda checked=False, idx=index: self._select_page(idx))
            self._sidebar_buttons_layout.addWidget(button)
            self._buttons.append(button)
        self._sidebar_buttons_layout.addStretch()

    def _select_page(self, index):
        self._stack.setCurrentIndex(index)
        for i, button in enumerate(self._buttons):
            button.setProperty('selected', i == index)
            button.style().unpolish(button)
            button.style().polish(button)

    #############
    # Overrides #
    #############

    def closeEvent(self, event):
        config = AppConfig()
        config.store_window_maximized(self.isMaximized())
        if not self.isMaximized():
            config.store_window_size(self.width(), self.height())
            config.store_window_position(self.x(), self.y())
        super().closeEvent(event)


if __name__ == '__main__':

    from main import run_toolbox

    run_toolbox()
