import ctypes
import importlib.util
import os
import sys
import types
import unittest
from unittest import mock


def load_plugin():
    mobase = types.ModuleType("mobase")
    mobase.IPlugin = type("IPlugin", (), {})
    mobase_widgets = types.ModuleType("mobase.widgets")
    mobase_widgets.TaskDialog = type("TaskDialog", (), {})
    mobase_widgets.TaskDialogButton = type("TaskDialogButton", (), {})

    qt = types.ModuleType("PyQt6")
    core = types.ModuleType("PyQt6.QtCore")
    core.QAbstractProxyModel = type("QAbstractProxyModel", (), {})
    core.QCoreApplication = type("QCoreApplication", (), {})
    core.QEvent = type("QEvent", (), {"Type": types.SimpleNamespace(Show=1)})
    core.QObject = type("QObject", (), {})
    core.QTimer = type("QTimer", (), {})
    core.qWarning = lambda message: None
    widgets = types.ModuleType("PyQt6.QtWidgets")
    widgets.QAbstractItemView = type(
        "QAbstractItemView", (), {"SelectionMode": types.SimpleNamespace(ExtendedSelection=2)}
    )
    widgets.QMessageBox = type(
        "QMessageBox", (), {
            "StandardButton": types.SimpleNamespace(Yes=3, Cancel=4),
            "Icon": types.SimpleNamespace(Question=5),
        }
    )
    for name in ("QApplication", "QMenu", "QPushButton", "QTreeView"):
        setattr(widgets, name, type(name, (), {}))

    modules = {
        "mobase": mobase,
        "mobase.widgets": mobase_widgets,
        "PyQt6": qt,
        "PyQt6.QtCore": core,
        "PyQt6.QtWidgets": widgets,
    }
    path = os.path.join(
        os.path.dirname(__file__), "..", "plugins", "BulkDeleteDownloads",
        "plugins", "BulkDeleteDownloads.py",
    )
    spec = importlib.util.spec_from_file_location("bulk_delete_downloads_test", path)
    module = importlib.util.module_from_spec(spec)
    with mock.patch.dict(sys.modules, modules):
        spec.loader.exec_module(module)
    return module


class RecycleFileTests(unittest.TestCase):
    def test_passes_double_terminated_unicode_path(self):
        plugin = load_plugin()
        path = "C:\\Downloads\\test-č.7z"

        def file_operation(argument):
            operation = ctypes.cast(
                argument, ctypes.POINTER(plugin.SHFILEOPSTRUCTW)
            ).contents
            address = ctypes.c_void_p.from_address(
                ctypes.addressof(operation) + plugin.SHFILEOPSTRUCTW.pFrom.offset
            ).value
            self.assertEqual(ctypes.wstring_at(address, len(path) + 2), path + "\0\0")
            return 0

        with mock.patch.object(ctypes.windll.shell32, "SHFileOperationW", side_effect=file_operation):
            with mock.patch.object(plugin.os.path, "exists", return_value=False):
                self.assertTrue(plugin.recycle_file(path))


if __name__ == "__main__":
    unittest.main()
