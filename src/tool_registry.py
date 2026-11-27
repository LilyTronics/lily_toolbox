"""
Loads all tool from the tools folder.
"""

from importlib.util import module_from_spec
from importlib.util import spec_from_file_location
from pathlib import Path

import src.app_data as AppData


class ToolsRegistry:

    def __init__(self):
        self._tools = []
        self._load_tools()

    ###########
    # Private #
    ###########

    def _load_tools(self):
        messages = []
        filename = ''
        try:
            for filename in Path(AppData.TOOLS_PATH).rglob('tool_info.py'):
                rel_path = filename.relative_to(AppData.TOOLS_PATH)
                name = str(rel_path.with_suffix(''))
                spec = spec_from_file_location(name, str(filename))
                module = module_from_spec(spec)
                spec.loader.exec_module(module)
                tool_info = getattr(module, 'ToolInfo')
                tool_info.PATH = filename.parent
                self._tools.append(tool_info)
                self._tools.sort(key=lambda x: (x.ORDER, x.NAME))
            filename = ''
        except Exception as e:
            messages.append(f'Error loading tool from: {filename}:\n{str(e)}')
        if len(messages) > 0:
            raise Exception('\n'.join(messages))

    ##########
    # Public #
    ##########

    def get_tools(self):
        return self._tools.copy()


if __name__ == '__main__':

    tr = ToolsRegistry()

    for t in tr.get_tools():
        print(t.ORDER, t.NAME, t.PATH)
