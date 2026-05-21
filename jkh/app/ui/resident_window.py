
from PyQt5.QtWidgets import *

class ResidentWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Личный кабинет")
        self.resize(1000, 700)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Личный кабинет жителя"))
        layout.addWidget(QPushButton("Передать показания"))
        layout.addWidget(QPushButton("Посмотреть квитанции"))
        layout.addWidget(QPushButton("Оплатить"))

        widget = QWidget()
        widget.setLayout(layout)

        self.setCentralWidget(widget)
