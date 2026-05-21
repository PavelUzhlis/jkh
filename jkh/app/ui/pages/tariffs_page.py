
from PyQt5.QtWidgets import *
from app.database.database import get_connection

class TariffsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(3)

        self.table.setHorizontalHeaderLabels([
            "ID", "Услуга", "Тариф"
        ])

        self.service = QLineEdit()
        self.service.setPlaceholderText("Услуга")

        self.price = QLineEdit()
        self.price.setPlaceholderText("Цена")

        btn = QPushButton("Добавить тариф")
        btn.clicked.connect(self.add_tariff)

        layout.addWidget(self.service)
        layout.addWidget(self.price)
        layout.addWidget(btn)
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_data()

    def load_data(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM tariffs")

        data = cursor.fetchall()

        self.table.setRowCount(len(data))

        for r, row in enumerate(data):
            for c, val in enumerate(row):
                self.table.setItem(r, c, QTableWidgetItem(str(val)))

        conn.close()

    def add_tariff(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tariffs(service_name,price) VALUES(?,?)",
            (self.service.text(), self.price.text())
        )

        conn.commit()
        conn.close()

        self.load_data()
