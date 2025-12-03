import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from PyQt5.QtWidgets import QMainWindow
from app.views.home_pages import Ui_MainWindow
from app.controllers.LoginController import LoginController
from app.controllers.RegisterController import RegisterController

class HomePageController:
    def __init__(self):
        self.window = QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)

        # hubungkan tombol di sini
        self.ui.BtnLogin.clicked.connect(self.go_login)
        self.ui.BtnRegister.clicked.connect(self.go_register)

    def start(self):
        self.window.show()

    def go_login(self):
        self.login_controller = LoginController(self.window)
        self.login_controller.start()


    def go_register(self):
        self.register_controller = RegisterController(self.window)
        self.register_controller.start()