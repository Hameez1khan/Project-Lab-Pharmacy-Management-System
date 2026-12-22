"""Local Lucide icons shared by navigation and action buttons."""
from pathlib import Path
from functools import lru_cache
from PyQt6.QtCore import QObject, QEvent, QSize, QByteArray, Qt
from PyQt6.QtGui import QIcon, QPixmap, QPainter, QPalette
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtWidgets import QPushButton
from i18n import T

NAV_ICONS = {
    "Dashboard": "layout-dashboard", "Point of Sale": "shopping-cart",
    "Products": "pill", "Batch Management": "package", "Prescriptions": "clipboard-list",
    "Sales History": "receipt", "Returned Items": "undo-2", "Purchasing": "truck",
    "Reports": "chart-no-axes-combined", "Audit Logs": "scroll-text",
    "Settings": "settings", "Logout": "log-out",
}
ACTION_ICONS = {
    "Search": "search", "Edit": "pencil", "Delete": "trash", "Download": "download",
    "Save": "save", "Add": "plus", "Return": "undo-2", "Return items": "undo-2",
    "Checkout": "shopping-cart", "Empty Cart": "trash", "Cancel": "x",
    "Confirm": "check", "Confirm Checkout": "check", "Continue": "arrow-right",
    "Previous": "arrow-left", "Next": "arrow-right", "Update Password": "save",
    "Show password": "eye", "Hide password": "eye-off", "Logout": "log-out",
}

@lru_cache(maxsize=256)
def icon(name, color="#087f72"):
    source = (Path(__file__).resolve().parent / "assets" / "lucide" / (name + ".svg")).read_text(encoding="utf-8")
    renderer = QSvgRenderer(QByteArray(source.replace("currentColor", color).encode()))
    pixmap = QPixmap(40, 40)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    renderer.render(painter)
    painter.end()
    pixmap.setDevicePixelRatio(2)
    return QIcon(pixmap)

class ActionIconFilter(QObject):
    def eventFilter(self, widget, event):
        if isinstance(widget, QPushButton) and event.type() == QEvent.Type.Show:
            text = widget.text().strip()
            for label, name in ACTION_ICONS.items():
                if text == T(label):
                    color = widget.palette().color(QPalette.ColorRole.ButtonText).name()
                    widget.setIcon(icon(name, color))
                    widget.setIconSize(QSize(18, 18))
                    break
        return False

def install_icons(app):
    app.lucide_filter = ActionIconFilter(app)
    app.installEventFilter(app.lucide_filter)
