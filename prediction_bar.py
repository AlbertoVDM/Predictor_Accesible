from PyQt5.QtWidgets import QWidget, QHBoxLayout, QPushButton
from PyQt5.QtCore import pyqtSignal


class PredictionBar(QWidget):
    # Señal que emite la palabra seleccionada
    prediction_clicked = pyqtSignal(str)

    def __init__(self, max_predictions=5):
        super().__init__()

        self.max_predictions = max_predictions
        self.buttons = []

        self.init_ui()

    def init_ui(self):
        self.layout = QHBoxLayout()
        self.setLayout(self.layout)

        for _ in range(self.max_predictions):
            btn = QPushButton("")
            btn.setObjectName("predictionButton")
            btn.setMinimumHeight(50)
            btn.setEnabled(False)  # desactivado hasta tener texto
            btn.clicked.connect(self.handle_click)

            self.layout.addWidget(btn)
            self.buttons.append(btn)

    def update_predictions(self, predictions):
        """
        predictions: lista de strings
        """
        for i, btn in enumerate(self.buttons):
            if i < len(predictions):
                btn.setText(predictions[i])
                btn.setEnabled(True)
            else:
                btn.setText("")
                btn.setEnabled(False)

    def handle_click(self):
        sender = self.sender()
        word = sender.text()

        if word:
            self.prediction_clicked.emit(word)