from PyQt5.QtWidgets import QWidget
from app.views.form_login import Ui_Form

class FormLogin(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
