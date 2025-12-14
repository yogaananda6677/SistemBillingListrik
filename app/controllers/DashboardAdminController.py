import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from PyQt5.QtWidgets import QMainWindow
from app.views.Admin.dashboard_admin import Ui_MainWindow
from app.session.session_manager import Session
from app.controllers.TagihanController import TagihanController
# from app.views.Admin.kelola_daya import Ui_MainWindow as KelolaDaya
from app.controllers.DayaController import DayaController
from app.controllers.TarifController import TarifController
from app.controllers.DiskonController import DiskonController
from app.controllers.PajakController import PajakController
from app.controllers.AdminRiwayatController import AdminRiwayatController
from app.controllers.KelolaAdminController import KelolaAdminController
from app.controllers.KelolaPelangganController import KelolaPelangganController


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

        self.ui.BtnDaya.clicked.connect(self.go_daya)

        self.ui.BtnTarif.clicked.connect(self.go_tarif)

        self.ui.BtnDiskon.clicked.connect(self.go_diskon)

        self.ui.BtnKelolaDiskon.clicked.connect(self.go_pajak)

        self.ui.BtnViewPembayaran.clicked.connect(self.go_laporan_riwayat)

        self.ui.BtnKelolaAdmin.clicked.connect(self.go_kelola_admin)

        self.ui.BtViewPelanggan.clicked.connect(self.go_kelola_pelanggan)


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

    def go_daya(self):
        self.daya = DayaController(self)
        self.daya.start()

    def go_tarif(self):
        self.tarif = TarifController(self)
        self.tarif.start()

    def go_diskon(self):
        self.diskon = DiskonController(self)
        self.diskon.start()

    def go_pajak(self):
        self.pajak = PajakController(self)
        self.pajak.start()

    def go_laporan_riwayat(self):

        self.laporan = AdminRiwayatController(self)
        self.laporan.start()

    def go_kelola_admin(self):
        self.kelolaAdmin = KelolaAdminController(self)
        self.kelolaAdmin.start()

    def go_kelola_pelanggan(self):
        self.kelolaPelanggan = KelolaPelangganController(self)
        self.kelolaPelanggan.start()

    
    



