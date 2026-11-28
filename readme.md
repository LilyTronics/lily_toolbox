# Lily Toolbox

Toolbox that runs various custom tools for Windows, created with Python and Qt.

Tools are dynamically loaded into the tool box GUI.

The tools are small Qt app that are loaded into the main panel.

The tools are loaded from a folder next to the exectable:

```
my_toolbox/
  |- lib/                   # Folder with libraries
  |- tools/                 # Folder with the tools
  |- LilyToolbox.exe        # Executable
  |- user_config.json       # Optional config file
```

The tools folder contain some example tools.

Settings can be changed using a user config file.
If the settings file does not exist, default settings are used.
An example config file is provided in the lib folder.
