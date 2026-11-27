"""
Build the executable
"""

import subprocess
import shutil
import time

from pathlib import Path

import src.app_data as AppData


def build_exe():
    print('Clean old builds')
    for folder in ["build", "dist"]:
        if Path(folder).exists():
            shutil.rmtree(folder)
    # Some times the folder is not actually removed before pyinstaller starts
    time.sleep(2)

    print('Prepare version info')
    version_tuple = ", ".join(AppData.APP_VERSION.split(".")) + ", 0"
    with open('src/version_info_template.txt', 'r', encoding='utf_8') as fp:
        content = fp.read()
    content = content.replace('_VERSION_TUPLE_', version_tuple)
    content = content.replace('_VERSION_STRING_', AppData.APP_VERSION)
    with open('version_info.txt', 'w', encoding='utf-8') as fp:
        fp.write(content)

    print('Run PyInstaller')
    subprocess.run(
        [
            'pyinstaller',
            '--windowed',
            '--contents-directory', 'lib',
            '--add-data', 'src/app.ico;.',
            '--name', AppData.APP_NAME,
            '--version-file', 'version_info.txt',
            '--icon=src/app.ico',
            'src/main.py'
        ],
        check=True,
    )

    print('Copy tools for testing')
    shutil.copytree('tools', 'dist/Lily Toolbox/tools')

    print('Remove build output')
    for folder in ['build']:
        if Path(folder).exists():
            shutil.rmtree(folder)
    for filename in ['version_info.txt', f'{AppData.APP_NAME}.spec']:
        if Path(filename).exists():
            Path(filename).unlink()


if __name__ == '__main__':

    build_exe()
