"""
Application styles.
"""

from src.user_config import UserConfig


uc = UserConfig()

APP_STYLES = """
#sidebar {
    border-radius: 8px;
    background-color: %s;
}

#titlebar {
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
    font-size: 16px;
    background-color: %s;
    color: #fff;
}

#toolview {
    border-bottom-left-radius: 8px;
    border-bottom-right-radius: 8px;
    border: 2px solid %s;
}

QScrollArea {
    border: none;
    background: transparent;
}

#scrollContent {
    background: transparent;
}

QPushButton {
    border: none;
    border-radius: 8px;
    background: transparent;
    background-color: %s;
}

QPushButton:hover {
    background-color: %s;
}

QPushButton[selected="true"] {
    background-color: %s;
}

""" % (
    uc.get_sidebar_color(),
    uc.get_sidebar_color(),
    uc.get_sidebar_color(),
    uc.get_button_color(),
    uc.get_button_hover_color(),
    uc.get_button_selected_color()
)


if __name__ == '__main__':

    print(APP_STYLES)
