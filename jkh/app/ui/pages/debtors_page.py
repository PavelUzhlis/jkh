
from PyQt5.QtWidgets import *

class DebtorsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Список должников"))

        table = QTableWidget()
        table.setColumnCount(4)

        table.setHorizontalHeaderLabels([
            "Квартира",
            "Владелец",
            "Сумма",
            "Статус"
        ])

        layout.addWidget(table)

        self.setLayout(layout)
