import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from CalculatorLogic import CalculatorLogic
from CalculatorScreen import CalculatorScreen




class MainCalculator(CalculatorScreen):



    def __init__(self, logic: CalculatorLogic) -> None:
        super().__init__()
        self.logic = logic
        self._connect_signals()



    def _connect_signals(self) -> None:
        action_map = {
            "C": self.logic.clear,
            "=": self.logic.calculate,
            "⌫": self.logic.backspace,
            "√x": self.logic.square_root,
            "x²": self.logic.square,
            "1/x": self.logic.reciprocal,
            "+/-": self.logic.toggle_sign,
            "CE": self.logic.clear,
        }

        for btn_text, btn_obj in self.buttons.items():
            if btn_text in action_map:
                method = action_map[btn_text]
                btn_obj.clicked.connect(
                    lambda _, m=method: self.set_display_text(m())
                )
            else:
                btn_obj.clicked.connect(
                    lambda _, txt=btn_text: self.set_display_text(
                        self.logic.append_character(txt)
                    )
                )



    def keyPressEvent(self, event) -> None:
        key = event.text()
        key_code = event.key()

        key_map = {
            "\r": "=",
            "\n": "=",
            "\b": "⌫",
            "\x1b": "C",  
        }

        target_btn = key_map.get(key, key)

        if target_btn in self.buttons:
            self.buttons[target_btn].animateClick()
        elif key_code == Qt.Key.Key_Return or key_code == Qt.Key.Key_Enter:
            self.buttons["="].animateClick()
        elif key_code == Qt.Key.Key_Backspace:
            self.buttons["⌫"].animateClick()
        elif key_code == Qt.Key.Key_Escape:
            self.buttons["C"].animateClick()
        else:
            super().keyPressEvent(event)




def main() -> None:
    app = QApplication(sys.argv)

    logic = CalculatorLogic()
    window = MainCalculator(logic)
    window.show()

    sys.exit(app.exec())





if __name__ == "__main__":
    main()