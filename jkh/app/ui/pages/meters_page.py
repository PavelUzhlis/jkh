
from PyQt5.QtWidgets import *

class MetersPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Контроль показаний"))
        layout.addWidget(QPushButton("Обновить"))

        table = QTableWidget()
        table.setColumnCount(5)

        table.setHorizontalHeaderLabels([
            "Квартира",
            "Услуга",
            "Предыдущие",
            "Текущие",
            "Дата"
        ])

        layout.addWidget(table)

        self.setLayout(layout)
