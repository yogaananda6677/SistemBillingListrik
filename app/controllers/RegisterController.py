import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from app.views.form_register import Ui_Form as FormRegister
from app.views.form_register_pelanggan import Ui_Form as FormRegisterPelanggan
from app.services.RegisterServices import RegisterService
from app.views.FormRegisterWidget import FormRegister
from app.views.FormRegisterPelangganWidget import FormRegisterPelanggan
from app.services.Pelanggan_services import PelangganServices as PS
from app.services.Pelanggan_subsidi_services import PelangganSubsidiServices 
from app.services.Pelanggan_non_subsidi_services import PelangganNonSubsidiServices
from app.services.Admin_services import AdminServices
from app.views.FormLoginWidget import FormLogin
from app.controllers.LoginController import LoginController

class RegisterController:
    def __init__(self, home_window):
        self.service = RegisterService()
        self.window = home_window

    def start(self):
        self.form1 = FormRegister()
        self.form1.ui.BtnSubmit.clicked.connect(self.next_step)
        self.form1.show()

    def next_step(self):
        basic_data = self.form1.get_basic_data()
        self.service.set_basic_data(**basic_data)

        if basic_data["role"].lower() == "pelanggan":
            self.form2 = FormRegisterPelanggan()
            self.form2.ui.BtnBack.clicked.connect(self.back_step)
            self.form2.ui.BtnSubmit.clicked.connect(self.savePelanggan)
            self.form2.show()
        else:
            self.saveAdmin()

        self.form1.close()

    def back_step(self):
        # Ambil kembali data yang pernah diinput
        data = self.service.get_all_data()

        self.form2.close()
        self.form1.show()

        # Refill input lama
        self.form1.ui.InNama.setText(data.get('nama', ''))
        self.form1.ui.InEmail.setText(data.get('email', ''))
        self.form1.ui.InUsername.setText(data.get('username', ''))
        self.form1.ui.InPassword.setText(data.get('password', ''))
        self.form1.ui.PickRole.setCurrentText(data.get('role', ''))


    def finish(self):
        additional_data = self.form2.get_additional_data()
        self.service.set_additional_data(**additional_data)
        self.form2.close()

    def saveAdmin(self):
        # Ambil semua data
        data = self.service.get_all_data()
        nama = data['nama']
        email = data['email']
        password = data['password']
        role = data['role']
        jabatan = 'Pegawai'
        username = data['username']

        AdminServices.create_admin(username, password, nama, email, role, jabatan)

        self.form1.close()

        # tampilkan form login
        self.go_login()

    def go_login(self):
        self.login_controller = LoginController(self.window)
        self.login_controller.start()



    def savePelanggan(self):
        # Ambil data lanjutan dari form pelanggan
        additional_data = self.form2.get_additional_data()

        # Simpan ke service
        self.service.set_additional_data(**additional_data)

        # Ambil semua data
        data = self.service.get_all_data()
        nama = data['nama']
        email = data['email']
        password = data['password']
        role = data['role']
        id_daya = data['id_daya']
        username = data['username']
        jenis_pelanggan = data['jenis_pelanggan']

        # Proses subsisi / non-subdisi
        pelanggan = PS.cek_jenis_pelanggan(jenis_pelanggan)
        if pelanggan:
            PelangganSubsidiServices.create_pelanggan_subsidi(username, password, nama, email, role, id_daya)
        else:
            PelangganNonSubsidiServices.create_pelanggan_non_subsidi(username, password, nama, email, role, id_daya)

        self.form2.close()

        # tampilkan form login
        self.go_login()
