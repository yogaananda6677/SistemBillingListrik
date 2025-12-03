from PyQt5.QtWidgets import QWidget
from app.views.Admin.form_create_tagihan import Ui_FormCreateTagihan

class FormCreateTagihan(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_FormCreateTagihan()
        self.ui.setupUi(self)

    def get_username(self):
        return self.ui.InUsername.text()

    def get_basic_data(self):
        return {
            "username": self.ui.InUsername.text(),
            "kwh_terakhir": self.ui.InUsername_2.text(),
            "bulan": self.ui.PickRole_2.currentText(),
            "tahun": self.ui.PickRole.currentText()
        }
