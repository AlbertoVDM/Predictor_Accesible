from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton
from PyQt5.QtCore import pyqtSignal


class VirtualKeyboard(QWidget):
    key_pressed = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.main_layout = QVBoxLayout()
        self.setLayout(self.main_layout)

        self.rows = [
            list("1234567890"),
            list("qwertyuiop"),
            list("asdfghjkl"),
            list("zxcvbnm")
        ]

        self.key_buttons = []

        for row in self.rows:
            row_layout = QHBoxLayout()
            button_row = []

            for char in row:
                btn = QPushButton(char)
                btn.setMinimumSize(60, 60)
                btn.clicked.connect(lambda checked, c=char: self.emit_key(c))
                row_layout.addWidget(btn)
                button_row.append(btn)

            self.key_buttons.append(button_row)
            self.main_layout.addLayout(row_layout)

        special_layout = QHBoxLayout()


        self.btn_space = QPushButton("ESPACIO")
        self.btn_space.setMinimumHeight(60)
        self.btn_space.clicked.connect(lambda: self.emit_key(" "))

        self.btn_backspace = QPushButton("BORRAR")
        self.btn_backspace.setMinimumSize(80, 60)
        self.btn_backspace.clicked.connect(lambda: self.emit_key("BACKSPACE"))

        self.btn_enter = QPushButton("ENTER")
        self.btn_enter.setMinimumSize(80, 60)
        self.btn_enter.clicked.connect(lambda: self.emit_key("\n"))

        special_layout.addWidget(self.btn_space)
        special_layout.addWidget(self.btn_backspace)
        special_layout.addWidget(self.btn_enter)

        self.main_layout.addLayout(special_layout)

    def emit_key(self, key):
        self.key_pressed.emit(key)

    