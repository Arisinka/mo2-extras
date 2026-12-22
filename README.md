# Mod Organizer 2 Plugins

A collection of small plugins for Mod Organizer 2.

## Development setup

On Windows, install **Python**, **Visual Studio Code**, and its Python and Pylance extensions. Open this repository in VS Code and run the following commands in a PowerShell terminal from the repository root. Python 3.12.3 and Qt/PyQt 6.7.1 match the versions bundled with MO2 2.5.2.

The current setup uses a virtual environment named .venv in the parent directory, alongside this repository. Create it only if it does not already exist:

    py -3.12 -m venv ..\.venv

Install the packages used by the current editor setup:

    & "..\.venv\Scripts\python.exe" -m pip install PyQt6==6.7.1 PyQt6-Qt6==6.7.1 mobase-stubs==2.5.2

In VS Code, choose **Python: Select Interpreter** and select the parent directory's .venv\Scripts\python.exe.

PyQt6 provides the Qt Python bindings for development. The mobase-stubs package provides editor type information only, it is not the actual MO2 runtime.

To run the regression test on Windows:

    & "..\.venv\Scripts\python.exe" -B -m unittest discover -s tests -p "test_bulk_delete_downloads.py" -v

The test uses simulated MO2, Qt, and Windows file operations.

## Windows Vista Theme Fix

Windows Vista Theme Fix is a plugin that improves command-link button text in dark themes using the **windowsvista** Qt base style (which is set as the default unless you change it).

It addresses dark blue text and the gradual color transition seen on buttons in dialogs such as **Delete Download**. The plugin uses the theme’s existing palette, no special QSS rules are required.

**Installation:** Copy `WindowsVistaThemeFix.py` into MO2's `plugins` folder and restart MO2.

**Compatibility:** Intended for dark themes using the `windowsvista` base style. Detection depends on the theme’s Qt palette, so results may vary between themes.

![WindowsVistaThemeFix](https://github.com/Arisinka/mo2-extras/blob/main/src/WindowsVistaThemeFix.gif)

## Windows 11 Title Bar

Give MO2's title bars a better match for your theme. This plugin uses each window's Qt palette to set the title bar and text colors, and updates them when the window's style or palette changes.

It works with both dark and light themes, without any special QSS rules. The result depends on the colors provided by the theme's palette, so it may not match every theme perfectly. If a palette color is invalid or fully transparent, Windows uses its default color for that part of the title bar.

**Requirements:** Windows 11 (build 22000 or newer).

**Installation:** Copy `Windows11TitleBar.py` into MO2's `plugins` folder and restart MO2.

![Windows11TitleBar](https://github.com/Arisinka/mo2-extras/blob/main/src/Windows11TitleBar.gif)

## Bulk Delete Downloads

Select multiple downloads in MO2's Downloads tab, right-click and choose **Delete Selected Downloads...** to move their archives and adjacent `.meta` files to the Windows Recycle Bin after confirmation. The confirmation shows up to ten file paths.

The plugin accepts completed ZIP, RAR and 7Z archives inside the configured Downloads folder. If any selection fails validation, nothing is moved. Once deletion starts, individual failures are reported, some files may already have been moved. Windows may warn before permanently deleting a file if it cannot be recycled.

**Installation:** Copy `BulkDeleteDownloads.py` into MO2's `plugins` folder and restart MO2.

**Compatibility:** Supports MO2 2.4.4 and 2.5.2.

![BulkDeleteDownloads](https://github.com/Arisinka/mo2-extras/blob/main/src/BulkDeleteDownloads.gif)