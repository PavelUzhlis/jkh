
from PyQt5.QtWidgets import *
from app.database.database import get_connection
from app.ui.admin_window import AdminWindow
from app.ui.resident_window import ResidentWindow

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Авторизация ЖКХ")
        self.resize(400, 300)

        layout = QVBoxLayout()

        self.login = QLineEdit()
        self.login.setPlaceholderText("Логин")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Пароль")
        self.password.setEchoMode(QLineEdit.Password)

        btn = QPushButton("Войти")
        btn.clicked.connect(self.auth)

        layout.addWidget(QLabel("Система ЖКХ"))
        layout.addWidget(self.login)
        layout.addWidget(self.password)
        layout.addWidget(btn)

        self.setLayout(layout)

    def auth(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE login=? AND password=?",
            (self.login.text(), self.password.text())
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            if user[3] == 'admin':
                self.window = AdminWindow()
            else:
                self.window = ResidentWindow()

            self.window.show()
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "Неверный вход")
