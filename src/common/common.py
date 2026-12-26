"""
Class containing the common componets.
"""

from src.common.check_list_box import CheckListBox
from src.common.console_widget import ConsoleWidget
from src.common.dialogs import Dialogs
from src.common.gui_sizes import GuiSizes
from src.common.gui_workers import GuiWorkers


class Common:

    check_list_box = CheckListBox
    console_widget = ConsoleWidget
    dialogs = Dialogs
    gui_sizes = GuiSizes
    gui_workers = GuiWorkers
