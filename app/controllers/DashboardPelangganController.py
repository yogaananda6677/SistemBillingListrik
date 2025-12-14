import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from PyQt5.QtWidgets import QMainWindow
from app.views.Pelanggan.dashboard_pelanggan import Ui_MainWindow
from app.session.session_manager import Session
from app.controllers.TagihanPelangganController import TagihanPelangganController
from app.services.Pelanggan_services import PelangganServices


class DashboardPelangganController:
    def __init__(self, home_window):
        self.home = home_window
        self.window = QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)


        # ambil user dari session
        user = Session.get_user()
        self.ui.NameUser.setText("Halo, " + user.name)

        self.id_pelanggan, self.id_daya = PelangganServices.get_id_pelanggan_id_daya(user.username)

        self.ui.BtnLogout.clicked.connect(self.logout)

        self.ui.BtnViewTagihan.clicked.connect(self.go_tagihan_pel)

        self.ui.BtnBayarTagihan.clicked.connect(self.go_riwayat)



    def start(self):
        # print("test shwo")
        self.window.show()

    def logout(self):
        Session.logout()
        self.window.close()
        self.home.show()


    def go_tagihan_pel(self):
        self.tagihan_pelanggan = TagihanPelangganController(self, self.id_pelanggan)
        self.tagihan_pelanggan.start()

    def go_riwayat(self):
        from app.controllers.RiwayatPembayaranController import RiwayatPembayaranController
        self.riwayat = RiwayatPembayaranController(self, self.id_pelanggan)
        self.riwayat.start()