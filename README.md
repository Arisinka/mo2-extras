# Mod Organizer 2 Plugins and Themes

A collection of plugins and themes for Mod Organizer 2.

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

![BulkDeleteDownloads](https://github.com/Arisinka/mo2-extras/blob/main/src/BulkDeleteDownloads.png)

## Skyrim v2 Theme

A dark Skyrim-inspired theme for Mod Organizer 2, with custom borders, icons, and controls. The stylesheet uses MO2's default `windowsvista` Qt base style.

**Base style history:**

- **Windows 11:** Native vertical lines appeared between modlist columns. Removing them with an item border rule also overrode MO2's conflict row colors, so Fusion was tested instead.
- **Fusion:** It preserved conflict colors without those column lines, but changed combobox popups and toolbar/menu appearance. The combobox height was fixed, but a new issue arose: the focus is now rendered differently within the Filters.
- **Windows Vista (MO2 default):** Chosen for further testing as an alternative. It still has limitations, including the checkbox line and other issues listed below.

**Installation:**

1. Copy `Skyrim v2.qss` and the `Skyrim v2` folder from [themes](themes/) into MO2's `stylesheets` folder. Keep the folder name unchanged, since the stylesheet refers to its files by relative path.
2. In MO2, open **Settings > Theme** and select **Skyrim v2** under **Style**.

**Known limitations:**

- **Disabled toolbar icons:** A disabled icon may look much like an enabled one. For example, the Update button is unavailable when MO2 is up to date, even if its icon does not look dimmed. QSS cannot assign a separate disabled image to this toolbar action through MO2's icon-loading mechanism.
- **Filters:** The filter list uses MO2's default state icons instead of the theme's custom checkboxes. MO2 sets these icons in code, so the QSS checkbox indicator rules do not replace them.
- **Disabled archive rows:** Items in the Archives/BSA list are disabled by MO2. Qt does not provide those items with the usual item hover state, so their hover highlight cannot be replaced reliably through QSS.
- **Mod Info Notes placeholder:** MO2 resets the notes placeholder color (to black color) when a Mod Info dialog is opened. The readable light-background workaround in the stylesheet is optional.
- **Mod Info Filetree icons:** QSS cannot replace or recolor the folder icon shown beside an `optional` directory.
- **Mod Info Conflict icons:** Conflict, warning, and content icons in the mod list are rendered directly by MO2 delegates. They are not QSS subcontrols and cannot be replaced with image or icon QSS properties.
- **Shortcut menu:** The icons inside the Shortcut dropdown retain MO2's own add/remove icons and change based on whether a shortcut exists. MO2 sets these action icons in code when the menu opens, so they cannot be individually replaced through QSS.
- **Notifications:** MO2 draws the number badge into the notification icon. It cannot be styled separately through QSS.

**Credits and licensing:**

- **Original theme:** Inspired by the [Skyrim theme](https://github.com/nikolay-borzov/modorganizer-themes) by chintsu_kun (nikolay-borzov). The Skyrim v2 stylesheet was written from scratch and is licensed under [GPL-3.0](LICENSE).
- **Icons:** Some icons are from [Lucide](https://lucide.dev/). Lucide icons are provided under the ISC license; icons derived from Feather also carry the MIT license. See the [icon license notices](themes/Skyrim%20v2/THIRD-PARTY-LICENSES.md).
- **Skyrim UI assets:** Some graphical assets are from [Skyrim UI Elements PNG Resources](https://www.nexusmods.com/skyrimspecialedition/mods/82169), uploaded by SanneARBY. The source page identifies Bethesda Game Studios as the owner of the original assets, those assets are subject to Bethesda's rights and are not covered by the stylesheet's GPL license.

![Windows11TitleBar](https://github.com/Arisinka/mo2-extras/blob/main/src/Skyrim-v2.png)