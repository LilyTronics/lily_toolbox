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

    # Clean __pycache__ in common folder
    shutil.rmtree('src/common/__pycache__')

    print('Run PyInstaller')
    subprocess.run(
        [
            'pyinstaller',
            '--windowed',
            '--contents-directory', 'lib',
            '--add-data', 'src/common:common',
            '--add-data', 'src/app.ico;.',
            '--add-data', 'src/user_config.json;.',
            '--add-data', 'update_toolbox.ps1;.',
            '--name', AppData.EXE_NAME,
            '--version-file', 'version_info.txt',
            '--icon=src/app.ico',
            # Extra libraries
            '--hidden-import=xmlrpc.client',
            'src/main.py'
        ],
        check=True,
    )

    print("Rename folder")
    release_folder = f'dist/{AppData.EXE_NAME}_windows_portable_{AppData.APP_VERSION}'
    shutil.move(f'dist/{AppData.EXE_NAME}', release_folder)
    print('Create release with examples')
    with_examples_folder = f'{release_folder}_with_examples'
    shutil.copytree(release_folder, with_examples_folder)
    print('Copy tools for testing')
    shutil.copytree('tools', f'{with_examples_folder}/tools')

    print('Remove build output')
    for folder in ['build']:
        if Path(folder).exists():
            shutil.rmtree(folder)
    for filename in ['version_info.txt', f'{AppData.EXE_NAME}.spec']:
        if Path(filename).exists():
            Path(filename).unlink()


if __name__ == '__main__':

    build_exe()
