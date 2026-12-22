import os
import unittest
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PyQt6.QtWidgets import QApplication, QPushButton
from ui_icons import icon, NAV_ICONS, install_icons

class LucideTests(unittest.TestCase):
    def test_icons_render_and_actions_receive_icons(self):
        app = QApplication.instance() or QApplication([])
        install_icons(app)
        for name in NAV_ICONS.values():
            self.assertFalse(icon(name).pixmap(20, 20).isNull())
        button = QPushButton('Search')
        button.show()
        app.processEvents()
        self.assertFalse(button.icon().isNull())
        button.close()

    def test_sidebar_has_lucide_icons_and_no_performance(self):
        from unittest.mock import patch
        from pathlib import Path
        from main_window import MainWindow
        from PyQt6.QtGui import QFont
        from ui_theme import app_stylesheet
        app = QApplication.instance() or QApplication([])
        app.setFont(QFont('Segoe UI', 10))
        app.setStyleSheet(app_stylesheet())
        with patch.object(MainWindow, 'show_dashboard'):
            window = MainWindow({'id': 1, 'username': 'administrator', 'role': 'admin'})
            self.assertNotIn('POS Performance', window.sidebar_buttons)
            for button in window.sidebar_buttons.values():
                self.assertFalse(button.icon().isNull())
            window.resize(1360, 900)
            window.show()
            app.processEvents()
            target = Path('build-updated/lucide-desktop.png')
            target.parent.mkdir(exist_ok=True)
            window.grab().save(str(target))
            window.close()
