import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from PyQt5.QtWidgets import QWidget
from app.views.form_register import Ui_Form as FormRegister
from app.views.form_register_pelanggan import Ui_Form as FormRegisterPelanggan
from app.services.RegisterServices import RegisterService
from app.views.FormRegisterWidget import Ui_Form as Ui_FormRegister

class RegisterController:
    def __init__(self):
        self.service = RegisterService()

    def start(self):
        self.form1 = Ui_FormRegister()
        self.form1.ui.BtnSubmit.clicked.connect(self.next_step)
        self.form1.show()

    def next_step(self):
        basic_data = self.form1.get_basic_data()
        self.service.set_basic_data(**basic_data)

        if basic_data["role"].lower() == "pelanggan":
            self.form2 = FormRegisterPelanggan()
            self.form2.ui.BtnSubmit.clicked.connect(self.finish)
            self.form2.show()

        self.form1.close()

    def finish(self):
        additional_data = self.form2.get_additional_data()
        self.service.set_additional_data(**additional_data)
        self.service.save_to_db()
        self.form2.close()