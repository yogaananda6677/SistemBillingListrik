import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from PyQt5.QtWidgets import QMainWindow
from app.views.Admin.dashboard_admin import Ui_MainWindow
from app.session.session_manager import Session
from app.controllers.TagihanController import TagihanController


class DashboardAdminController:
    def __init__(self, home_window):
        self.home = home_window
        self.window = QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)

        # ambil user dari session
        user = Session.get_user()
        self.ui.NameUser.setText("Halo, " + user.name)

        self.ui.BtnLogout.clicked.connect(self.logout)

        self.ui.BtnTagihan.clicked.connect(self.go_tagihan)

    def start(self):
        # print("test shwo")
        self.window.show()

    def logout(self):
        Session.logout()
        self.window.close()
        self.home.show()

    def go_tagihan(self):
        self.tagihan = TagihanController(self.window)
        self.tagihan.start()



