
import sys
from PyQt5.QtWidgets import QApplication
from app.database.database import init_db
from app.ui.login_window import LoginWindow

if __name__ == "__main__":
    init_db()

    app = QApplication(sys.argv)

    window = LoginWindow()
    window.show()

    sys.exit(app.exec_())
