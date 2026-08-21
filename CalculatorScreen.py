import os
import sys
import ctypes  
from typing import Dict, List
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, 
    QGridLayout, QLineEdit, QPushButton, QSizePolicy
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon  


class CalculatorScreen(QWidget):

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.buttons: Dict[str, QPushButton] = {}
        
        self._setup_ui()
        self._load_stylesheet("style.qss")

    def _setup_ui(self) -> None:
        self.setWindowTitle("Calculator")
        self.setMinimumSize(320, 480)

        # 2. تعيين الأيقونة للشريط العلوي
        icon_path = os.path.join(os.path.dirname(__file__), "calculator.png") # ضع اسم ملف الأيقونة هنا
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(12, 12, 12, 12)
        self.main_layout.setSpacing(10)

        self.display = QLineEdit()
        self.display.setFixedHeight(60)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setReadOnly(True)
        self.display.setText("0")
        self.main_layout.addWidget(self.display)

        self._create_buttons()

    def _create_buttons(self) -> None:
        buttons_layout = QGridLayout()
        buttons_layout.setSpacing(6)

        buttons_grid: List[List[str]] = [
            ["%", "CE", "C", "⌫"],
            ["1/x", "x²", "√x", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="]
        ]

        for row, keys in enumerate(buttons_grid):
            for col, key in enumerate(keys):
                btn = QPushButton(key)
                btn.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
                btn.setMinimumSize(QSize(60, 50))
                
                buttons_layout.addWidget(btn, row, col)
                self.buttons[key] = btn

        self.main_layout.addLayout(buttons_layout)

    def _load_stylesheet(self, filename: str) -> None:
        file_path = os.path.join(os.path.dirname(__file__), filename)
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())

    def set_display_text(self, text: str) -> None:
        self.display.setText(text if text else "0")

    def get_display_text(self) -> str:
        return self.display.text()


if __name__ == "__main__":
    if sys.platform == "win32":
        myappid = "mycompany.mycalculator.app.1.0"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

    app = QApplication(sys.argv)
    
    app_icon_path = os.path.join(os.path.dirname(__file__), "calculator.png")
    if os.path.exists(app_icon_path):
        app.setWindowIcon(QIcon(app_icon_path))
        
    view = CalculatorScreen()
    view.show()
    
    sys.exit(app.exec())