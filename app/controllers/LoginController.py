import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.views.FormLoginWidget import FormLogin
from app.services.User_Services import UserServices
from PyQt5.QtWidgets import QMessageBox
from app.controllers.DashboardPelangganController import DashboardPelangganController
from app.controllers.DashboardAdminController import DashboardAdminController

class LoginController:
    def __init__(self, home_window):
        self.home = home_window 
        self.form = FormLogin()
        self.form.ui.BtnSubmit.clicked.connect(self.do_login)

    def start(self):
        self.form.show()

    def do_login(self):
        username = self.form.ui.InUsername.text()
        password = self.form.ui.InPassword.text()

        user = UserServices.login(username, password)

        if user:
            QMessageBox.information(self.form, "Success", "Login berhasil!")
            self.open_dashboard(user.role)
            self.form.hide()
            self.home.hide()
            
        else:
            QMessageBox.warning(self.form, "Error", "Username atau Password salah!")

    def open_dashboard(self, role):
        if role == "admin":
            self.dashboardAdmin = DashboardAdminController(self.home)
            self.dashboardAdmin.start()
            self.form.close()
        else:
            self.dashboardPelanggan = DashboardPelangganController(self.home)
            self.dashboardPelanggan.start()
            self.form.close()

