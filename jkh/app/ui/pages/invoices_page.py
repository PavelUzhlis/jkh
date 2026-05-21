
from PyQt5.QtWidgets import *
from app.services.calculation_service import batch_calculation

class InvoicesPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("Начисления")

        btn = QPushButton("Пакетный расчет")
        btn.clicked.connect(self.calculate)

        layout.addWidget(title)
        layout.addWidget(btn)

        self.setLayout(layout)

    def calculate(self):
        batch_calculation()

        QMessageBox.information(
            self,
            "Успешно",
            "Начисления сформированы"
        )
