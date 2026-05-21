
from PyQt5.QtWidgets import *
from app.database.database import get_connection

class ApartmentsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Квартира",
            "ФИО",
            "Площадь",
            "Жильцы",
            "Баланс"
        ])

        self.number = QLineEdit()
        self.number.setPlaceholderText("Номер квартиры")

        self.owner = QLineEdit()
        self.owner.setPlaceholderText("ФИО")

        add_btn = QPushButton("Добавить")
        add_btn.clicked.connect(self.add_apartment)

        layout.addWidget(self.number)
        layout.addWidget(self.owner)
        layout.addWidget(add_btn)
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.load_data()

    def load_data(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM apartments")
        data = cursor.fetchall()

        self.table.setRowCount(len(data))

        for row_index, row in enumerate(data):
            for col_index, value in enumerate(row):
                self.table.setItem(
                    row_index,
                    col_index,
                    QTableWidgetItem(str(value))
                )

        conn.close()

    def add_apartment(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO apartments(apartment_number, owner_name) VALUES(?,?)",
            (self.number.text(), self.owner.text())
        )

        conn.commit()
        conn.close()

        self.load_data()
