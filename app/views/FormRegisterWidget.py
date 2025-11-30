from PyQt5.QtWidgets import QWidget
from app.views.form_register import Ui_Form

class FormRegister(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

    def get_basic_data(self):
        return {
            "role": self.ui.PickRole.currentText(),
            "nama": self.ui.InNama.text(),
            "email": self.ui.InEmail.text(),
            "username": self.ui.InUsername.text(),
            "password": self.ui.InPassword.text()
        }
