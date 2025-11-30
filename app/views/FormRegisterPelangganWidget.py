from PyQt5.QtWidgets import QWidget
from app.views.form_register_pelanggan import Ui_Form

class FormRegisterPelanggan(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

    def get_additional_data(self):
        return {
            "jenis_pelanggan": self.ui.PickRole.currentText(),
            "id_daya": self.ui.PickRole_3.currentData(),
        }
