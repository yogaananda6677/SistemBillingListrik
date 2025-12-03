import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from PyQt5.QtWidgets import QMainWindow
from app.views.Pelanggan.dashboard_pelanggan import Ui_MainWindow
from app.session.session_manager import Session


class DashboardPelangganController:
    def __init__(self, home_window):
        self.home = home_window
        self.window = QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)

        # ambil user dari session
        user = Session.get_user()
        self.ui.NameUser.setText("Halo, " + user.name)

        self.ui.BtnLogout.clicked.connect(self.logout)

    def start(self):
        # print("test shwo")
        self.window.show()

    def logout(self):
        Session.logout()
        self.window.close()
        self.home.show()

