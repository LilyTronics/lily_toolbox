"""
Read the user configuration.
"""

import json

import src.app_data as AppData


class UserConfig:

    _DEFAULTS = {
        "icon_size": 48,
        "sidebar_color": "#303030",
        "button_color": "#404040",
        "button_hover_color": "#606060",
        "button_selected_color": "#0070d0"
    }

    def __init__(self):
        self._config = {}
        try:
            with open(AppData.USER_CONFIG, 'r', encoding='utf-8') as fp:
                self._config = json.load(fp)
        except:
            pass

    def get_app_name(self):
        return self._config.get('app_name', AppData.APP_NAME)

    def get_icon_size(self):
        return self._config.get('icon_size', self._DEFAULTS['icon_size'])

    def get_sidebar_color(self):
        return self._config.get('sidebar_color', self._DEFAULTS['sidebar_color'])

    def get_button_color(self):
        return self._config.get('button_color', self._DEFAULTS['button_color'])

    def get_button_hover_color(self):
        return self._config.get('button_hover_color', self._DEFAULTS['button_hover_color'])

    def get_button_selected_color(self):
        return self._config.get('button_selected_color', self._DEFAULTS['button_selected_color'])


if __name__ == '__main__':

    print(AppData.USER_CONFIG)
    uc = UserConfig()
    print('App name             :', uc.get_app_name())
    print('Icon size            :', uc.get_icon_size())
    print('Sidebar color        :', uc.get_sidebar_color())
    print('Button color         :', uc.get_button_color())
    print('Button hover color   :', uc.get_button_hover_color())
    print('Button selected color:', uc.get_button_selected_color())
