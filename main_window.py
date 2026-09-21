import sys
import pyttsx3
import threading
import multiprocessing
import re

from PyQt5.QtGui import QFont, QIcon, QTextDocument
from PyQt5.QtPrintSupport import QPrinter, QPrintDialog

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton,
    QFileDialog, QSizePolicy,
    QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton,
    QFileDialog, QSizePolicy,
    QDialog, QLabel, QScrollArea
)


from PyQt5.QtCore import QSize, QTimer

from predictor import Predictor
from virtual_keyboard import VirtualKeyboard
from prediction_bar import PredictionBar
from training_corpus import TrainingCorpus
from PyQt5.QtCore import Qt
from PyQt5.QtCore import QTimer
from functools import partial


def speak_process(text):

    import pyttsx3

    try:

        engine = pyttsx3.init()

        engine.setProperty('rate', 110)

        engine.setProperty('volume', 1.0)

        engine.say(text)

        engine.runAndWait()

        engine.stop()

    except Exception as e:

        print("Error TTS:", e)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        from PyQt5.QtWidgets import QDesktopWidget

        screen = QDesktopWidget().availableGeometry()
        self.setGeometry(screen)

        self.setWindowIcon(QIcon("icons/palabra.ico"))
        self.setWindowTitle("PREDICTOR DE LALES")

        self.predictor = Predictor()
        self.keyboard = VirtualKeyboard()
        self.prediction_bar = PredictionBar()

        self.tts_lock = threading.Lock()

        self.init_ui()

        QTimer.singleShot(100, self.text_edit.setFocus)

        self.keyboard.key_pressed.connect(self.handle_key)
        self.prediction_bar.prediction_clicked.connect(self.insert_prediction)
        self.text_edit.textChanged.connect(self.update_predictions)

        self.predictor.rebuild(TrainingCorpus.get_default_text())

    def init_ui(self):
        main_widget = QWidget()
        main_layout = QVBoxLayout()

        self.setStyleSheet("""
            QPushButton {
                font-size: 48px;
            }

            QPushButton#actionButton {
                font-size: 48px;
            }
            """)

        main_layout.setStretch(0, 1)
        main_layout.setStretch(1, 4)
        main_layout.setStretch(2, 1)
        main_layout.setStretch(3, 4)

        # ---------------- TOOLBAR ----------------
        toolbar_layout = QHBoxLayout()

        #btn_close = QPushButton("✕")
        #btn_min = QPushButton("_")
        #btn_close.clicked.connect(self.close)
        #btn_min.clicked.connect(self.showMinimized)
        #toolbar_layout.addWidget(btn_min)
        #toolbar_layout.addWidget(btn_close)

        self.btn_save_phrase= QPushButton("Guardar Frase")
        self.btn_add_word = QPushButton("Guardar palabra")
        self.btn_copy = QPushButton("Copiar")
        self.btn_phrases = QPushButton("Frases")
        self.btn_read = QPushButton("Leer")

        for btn in [self.btn_save_phrase,self.btn_add_word,self.btn_copy,self.btn_phrases,self.btn_read]:

            btn.setObjectName("actionButton")

            btn.setMinimumHeight(30)
            btn.setMaximumHeight(50)

            btn.setIconSize(QSize(18, 18))

            btn.setStyleSheet("""
                font-size: 16px;
                padding: 2px;
                margin: 2px;
            """)

            btn.setSizePolicy(
                QSizePolicy.Expanding,
                QSizePolicy.Fixed
            )

            toolbar_layout.addWidget(btn)

        self.btn_save_phrase.setIcon(QIcon("icons/save_phrase.png"))
        self.btn_add_word.setIcon(QIcon("icons/add_word.png"))
        self.btn_copy.setIcon(QIcon("icons/copy.png"))
        self.btn_phrases.setIcon(QIcon("icons/phrases.png"))
        self.btn_read.setIcon(QIcon("icons/read.png"))

        for btn in [self.btn_save_phrase,self.btn_add_word,self.btn_copy,self.btn_phrases,self.btn_read]:
            btn.setIconSize(QSize(18, 18))

        self.btn_save_phrase.setIconSize(QSize(80, 80))
        self.btn_add_word.setIconSize(QSize(80, 80))
        self.btn_copy.setIconSize(QSize(80, 80))
        self.btn_phrases.setIconSize(QSize(80, 80))
        self.btn_read.setIconSize(QSize(80, 80))

        self.btn_save_phrase.clicked.connect(self.save_phrase)
        self.btn_add_word.clicked.connect(self.add_current_word)
        self.btn_phrases.clicked.connect(self.show_phrases)
        self.btn_copy.clicked.connect(self.copy_text)
        self.btn_read.clicked.connect(self.read_text)


        main_layout.addLayout(toolbar_layout)

        # ---------------- TEXT EDIT ----------------
        self.text_edit = QTextEdit()
        self.text_edit.setFocus()
        self.text_edit.setCursorWidth(4)
        self.text_edit.setTextCursor(self.text_edit.textCursor())
        self.text_edit.setStyleSheet("""
            QTextEdit {
                font-size: 72px;
                color: black;
                background-color: white;
            }

            QTextEdit:focus {
                border: 2px solid #4A90E2;
            }
            """)
        main_layout.addWidget(self.text_edit)

        # ---------------- PREDICTIONS ----------------
        main_layout.addWidget(self.prediction_bar)

        # ---------------- KEYBOARD ----------------
        keyboard_layout = QVBoxLayout()

        rows = [
            "1234567890",
            "qwertyuiop",
            "asdfghjkl",
            "zxcvbnm"
        ]

        for row in rows:
            row_layout = QHBoxLayout()

            for char in row:
                btn = QPushButton(char)
                btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                btn.clicked.connect(lambda checked, c=char: self.insert_text(c))
                row_layout.addWidget(btn)

            keyboard_layout.addLayout(row_layout)

        # ---------------- SPECIAL KEYS ----------------
        special_layout = QHBoxLayout()

        btn_space = QPushButton("ESPACIO")
        btn_back = QPushButton("BORRAR")
        btn_clear = QPushButton("BORRAR TODO")
        btn_delete_word = QPushButton("BORRAR PALABRA")

        for b in [btn_space, btn_back, btn_clear, btn_delete_word]:
            b.setObjectName("actionButton")
            special_layout.addWidget(b)

        btn_space.clicked.connect(lambda: self.insert_text(" "))
        btn_back.clicked.connect(self.delete_text)
        btn_clear.clicked.connect(self.text_edit.clear)
        btn_delete_word.clicked.connect(self.delete_current_word)

        keyboard_layout.addLayout(special_layout)

        main_layout.addLayout(keyboard_layout)

        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)



    # ---------------- TEXTO ----------------
    def insert_text(self, char):
        self.text_edit.setFocus()
        cursor = self.text_edit.textCursor()
        cursor.insertText(char)
        self.text_edit.setTextCursor(cursor)
        self.text_edit.ensureCursorVisible()

    def handle_key(self, key):
        self.text_edit.setFocus()
        cursor = self.text_edit.textCursor()
        if key == "BACKSPACE":
           cursor.deletePreviousChar()
        elif key == "\n":
           cursor.insertText("\n")
        else:
           cursor.insertText(key)
        self.text_edit.setTextCursor(cursor)
        self.text_edit.ensureCursorVisible()

        if key == "BACKSPACE":
            cursor.deletePreviousChar()
        else:
            cursor.insertText(key)

        self.text_edit.setTextCursor(cursor)

    def delete_text(self):
        cursor = self.text_edit.textCursor()
        cursor.deletePreviousChar()

    def clear_predictions(self):
        for button in self.buttons:
            button.setText("")
            button.hide()    
    
    def delete_current_word(self):

        cursor = self.text_edit.textCursor()

        cursor.movePosition(cursor.PreviousWord, cursor.KeepAnchor)

        cursor.removeSelectedText()

        self.text_edit.setTextCursor(cursor)

    # ---------------- PREDICCIONES ----------------
    def insert_prediction(self, word):
        cursor = self.text_edit.textCursor()
        cursor.select(cursor.WordUnderCursor)
        cursor.removeSelectedText()
        cursor.insertText(word + " ")
        self.text_edit.setTextCursor(cursor)

    def update_predictions(self):
        text = self.text_edit.toPlainText()
        words = text.split()
        last_word = words[-1] if words else ""
        predictions = self.predictor.get_suggestions(last_word)
        self.prediction_bar.update_predictions(predictions)

    # ---------------- GUARDAR FRASE ----------------
    def save_phrase(self):

        text = self.text_edit.toPlainText().strip().lower()

        if not text:
            return

        try:
            with open("frases.txt", "r", encoding="utf-8") as f:
                frases = [line.strip() for line in f.readlines()]
        except FileNotFoundError:
            frases = []

        # evitar duplicados
        if text not in frases:

            with open("frases.txt", "a", encoding="utf-8") as f:
                f.write(text + "\n")
        
        self.mostrar_confirmacion("Frase guardada")

    def save_file(self):
        file_name, _ = QFileDialog.getSaveFileName(self, "Guardar archivo", "", "Text Files (*.txt)")
        if file_name:
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(self.text_edit.toPlainText())

    def show_phrases(self):

        dialog = QDialog(self)
        dialog.setWindowTitle("Frases")

        # Pantalla completa real
        from PyQt5.QtWidgets import QDesktopWidget
        screen = QDesktopWidget().availableGeometry()
        dialog.setGeometry(screen)

        scroll = QScrollArea()
        container = QWidget()
        layout = QVBoxLayout()

        try:
            #Leer frases
            with open("frases.txt", "r", encoding="utf-8") as f:
                phrases = [line.strip() for line in f.readlines() if line.strip()]

            for phrase in phrases:

                row = QHBoxLayout()

                # =========================
                # BOTÓN FRASE
                # =========================
                btn_phrase = QPushButton(phrase)

                btn_phrase.setSizePolicy(
                    QSizePolicy.Expanding,
                    QSizePolicy.Fixed
                )

                btn_phrase.setMinimumHeight(120)
                btn_phrase.setMaximumHeight(140)
                btn_phrase.setMaximumWidth(1700)

                btn_phrase.setStyleSheet("""
                    font-size: 52px;
                    padding: 20px;
                    text-align: left;
                """)

                btn_phrase.clicked.connect(
                    lambda checked, p=phrase, d=dialog: self.select_phrase(p, d)
                )

                # =========================
                # BOTÓN BORRAR
                # =========================
                btn_delete = QPushButton()

                btn_delete.setIcon(QIcon("icons/menos.png"))
                btn_delete.setIconSize(QSize(40, 40))

                btn_delete.setFixedWidth(80)

                btn_delete.setSizePolicy(
                    QSizePolicy.Fixed,
                    QSizePolicy.Fixed
                )

                btn_delete.clicked.connect(
                    partial(self.delete_phrase, phrase, dialog)
                )

                # =========================
                # LAYOUT DE FILA
                # =========================
                row.addWidget(btn_phrase, 1)
                row.addWidget(btn_delete, 0)

                row.setSizeConstraint(QHBoxLayout.SetDefaultConstraint)

                layout.addLayout(row)

            layout.setSizeConstraint(QVBoxLayout.SetMinimumSize)

        except Exception as e:
            error_label = QLabel(f"Error cargando frases:\n{e}")
            layout.addWidget(error_label)

        container.setLayout(layout)

        scroll.setWidget(container)
        scroll.setWidgetResizable(True)

        # =========================
        # FLECHAS SCROLL
        # =========================
        arrows_layout = QHBoxLayout()

        btn_scroll_up = QPushButton()
        btn_scroll_up.setIcon(QIcon("icons/flecha_arriba.png"))
        btn_scroll_up.setIconSize(QSize(64, 64))
        btn_scroll_up.setMinimumHeight(90)

        btn_scroll_up.clicked.connect(
            lambda: scroll.verticalScrollBar().setValue(
                scroll.verticalScrollBar().value() - 300
            )
        )

        btn_scroll_down = QPushButton()
        btn_scroll_down.setIcon(QIcon("icons/flecha_abajo.png"))
        btn_scroll_down.setIconSize(QSize(64, 64))
        btn_scroll_down.setMinimumHeight(90)

        btn_scroll_down.clicked.connect(
            lambda: scroll.verticalScrollBar().setValue(
                scroll.verticalScrollBar().value() + 300
            )
        )

        arrows_layout.addWidget(btn_scroll_up)
        arrows_layout.addWidget(btn_scroll_down)

        # =========================
        # DIALOG LAYOUT FINAL
        # =========================
        dialog_layout = QVBoxLayout()
        dialog_layout.addWidget(scroll)
        dialog_layout.addLayout(arrows_layout)

        dialog.setLayout(dialog_layout)

        dialog.exec_()

    def resizeEvent(self, event):

        super().resizeEvent(event)

        # Tamaño proporcional de los botones superiores
        button_height = self.height() * 0.06

        for btn in [
            self.btn_save_phrase,
            self.btn_add_word,
            self.btn_copy,
            self.btn_phrases,
            self.btn_read
        ]:
            btn.setFixedHeight(int(button_height))

            # Icono proporcional al botón
            icon_size = int(button_height * 0.45)
            btn.setIconSize(QSize(icon_size, icon_size))

            # Texto proporcional
            font = btn.font()
            font.setPointSize(int(button_height * 0.25))
            btn.setFont(font)
    
    def insert_phrase(self, phrase):

        cursor = self.text_edit.textCursor()

        cursor.insertText(phrase + " ")

        self.text_edit.setTextCursor(cursor)
        
    def select_phrase(self, phrase, dialog):

        self.insert_phrase(phrase)

        dialog.close()

    # ---------------- TTS ----------------
    def read_text(self):

        text = self.text_edit.toPlainText()

        if text.strip():

            thread = threading.Thread(
                target=speak_process,
                args=(text,),
                daemon=True
            )

            thread.start()


    # ---------------- AÑADIR PALABRA ----------------
    def add_current_word(self):
        text = self.text_edit.toPlainText().lower()

        if not text.strip():
            return

        words = re.findall(r"\b\w+\b", text)

        for word in words:
            TrainingCorpus.add_text_if_new(word)

        self.predictor.rebuild(TrainingCorpus.get_default_text())

        self.mostrar_confirmacion("Palabra guardada")
    

    # ---------------- COPIAR TEXTO ----------------

    def copy_text(self):
        text = self.text_edit.toPlainText()

        if text:
            QApplication.clipboard().setText(text)

        self.mostrar_confirmacion("Texto copiado")
                                            

    # ---------------- BORRAR FRASE ----------------

    def delete_phrase(self, phrase, dialog):

        phrase = phrase.strip()

        if not phrase:
            return

        try:
            # leer archivo correctamente
            with open("frases.txt", "r", encoding="utf-8") as f:
                frases = [line.strip() for line in f.readlines()]

            print("DEBUG frase a borrar:", repr(phrase))
            print("DEBUG frases en archivo:", frases)

            # SOLO eliminar coincidencia exacta
            nuevas_frases = []

            for f in frases:
                if f.strip() != phrase:
                    nuevas_frases.append(f)

            # escribir de nuevo SOLO lo que queda
            with open("frases.txt", "w", encoding="utf-8") as f:
                for item in nuevas_frases:
                    f.write(item + "\n")

            dialog.close()
            self.show_phrases()

        except Exception as e:
            print("Error borrando frase:", e)



    # ---------------- MOSTRAR CONFIRMACION ----------------

    def mostrar_confirmacion(self, mensaje):
        self.confirmacion = QLabel(mensaje, self)

        self.confirmacion.setAlignment(Qt.AlignCenter)

        self.confirmacion.setFixedSize(
            int(self.width() * 0.45),
            int(self.height() * 0.18)
        )

        self.confirmacion.setStyleSheet("""
            QLabel {
                background-color: #333333;
                color: white;
                border-radius: 20px;
                font-size: 32px;
                font-weight: bold;
            }
        """)

        # Centrar en la ventana
        x = (self.width() - self.confirmacion.width()) // 2
        y = (self.height() - self.confirmacion.height()) // 2

        self.confirmacion.move(x, y)
        self.confirmacion.raise_()
        self.confirmacion.show()

        # Desaparece después de 1,5 segundos
        QTimer.singleShot(1500, self.confirmacion.hide)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())