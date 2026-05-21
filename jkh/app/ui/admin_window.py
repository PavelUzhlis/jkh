
from PyQt5.QtWidgets import *
from app.ui.pages.apartments_page import ApartmentsPage
from app.ui.pages.tariffs_page import TariffsPage
from app.ui.pages.meters_page import MetersPage
from app.ui.pages.invoices_page import InvoicesPage
from app.ui.pages.debtors_page import DebtorsPage

class AdminWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Администратор ЖКХ")
        self.resize(1300, 800)

        tabs = QTabWidget()

        tabs.addTab(ApartmentsPage(), "Квартиры")
        tabs.addTab(TariffsPage(), "Тарифы")
        tabs.addTab(MetersPage(), "Показания")
        tabs.addTab(InvoicesPage(), "Начисления")
        tabs.addTab(DebtorsPage(), "Должники")

        self.setCentralWidget(tabs)
