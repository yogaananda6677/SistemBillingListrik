import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)
from PyQt5.QtWidgets import QMainWindow, QMessageBox
from app.session.session_manager import Session
from app.views.Admin.kelola_tagihan import Ui_MainWindow
from app.views.Admin.widget_create_tagihan import FormCreateTagihan
from app.services.Pelanggan_services import PelangganServices
from app.services.Tagihan_services import Tagihan_services
from app.views.Admin.tagihan_pelanggan import Ui_MainWindow as Ui_UpdateTagihan
from app.controllers.KelolaTagihanController import KelolaTagihanController

class TagihanController:
    def __init__(self, dashboard_window):
        self.dashboard = dashboard_window
        self.window = QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)

        self.btn_create_tagihan = self.ui.BtnCreate
        self.btn_create_tagihan.clicked.connect(self.go_create_tagihan)

        self.btn_back = self.ui.BtnLogout
        self.btn_back.clicked.connect(self.back)

        self.btn_update_tagihan = self.ui.BtnView
        self.btn_update_tagihan.clicked.connect(self.go_kelola_tagihan)
        self.ui.BtnDelete.hide()
        self.ui.BtnTagihan_3.hide()

        self.dialog = None
        self.selected_user = None


    def start(self):
        self.window.show()
        self.window.raise_()
        self.window.activateWindow()
        self.ui.NameUser.setText("Halo, " + Session.get_user().name)
        self.dashboard.hide()


    def back(self):
        print("back clicked")
        self.window.close()
        self.dashboard.show()

    def close_dialog(self):
        self.dialog.close()
        self.dialog = None
        self.selected_user = None

    # ========== CREATE TAGIHAN ==========
    
    def go_create_tagihan(self):
        self.dialog = FormCreateTagihan()
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()

        # self.dialog.ui.BtnSearch.clicked.connect(self.search_username)
        self.dialog.ui.InUsername.hide()
        self.dialog.ui.InUsername_2.hide()
        self.dialog.ui.BtnSearch.hide()
        self.dialog.ui.BtnBack.clicked.connect(self.close_dialog)
        self.dialog.ui.BtnSubmit.clicked.connect(self.create_tagihan)

    




    # def search_username(self):
    #     username = self.dialog.get_username()
    #     data = PelangganServices.find_pelanggan_by_username(username)

    #     if data is None:
    #         self.selected_user = None
    #         QMessageBox.warning(self.dialog, "Tidak Ditemukan",
    #                             f"Pelanggan dengan username '{username}' tidak ditemukan.")
    #         return False

    #     self.selected_user = data

    #     QMessageBox.information(self.dialog, "Pelanggan Ditemukan",
    #                             f"Data pelanggan ditemukan: {data.nama if hasattr(data, 'nama') else ''}")

    #     return True


    def create_tagihan(self):
        # if self.selected_user is None:
        #     QMessageBox.warning(self.dialog, "Error", "Silakan cari username terlebih dahulu.")
        #     return False

        data = self.get_data_create_tagihan()
        # username = data["username"]
        # kwh_baru = int(data["kwh_terakhir"])

        # if not self.cek_tagihan(kwh_baru, username):
        #     return False

        bulan = int(data["bulan"])
        tahun = int(data["tahun"])

        if Tagihan_services.tagihan_verivikasi(bulan, tahun):
            QMessageBox.warning(self.dialog, "Error", "Tagihan sudah dibuat.")
            return False
        
        Tagihan_services.generate_all_tagihan( bulan, tahun)


        QMessageBox.information(self.dialog, "Tagihan Dibuat",
                                f"Tagihan  pada bulan {bulan}/{tahun} telah dibuat.")
        # self.dialog.ui.InUsername.clear()
        # self.dialog.ui.InUsername_2.clear()
        # self.dialog.ui.InUsername.isVisible(False)
        # self.dialog.ui.InUsername_2.isVisible(False)
        # self.dialog.ui.BtnSearch.isVisible(False)
        self.dialog.ui.PickRole.setCurrentIndex(0)
        self.dialog.ui.PickRole_2.setCurrentIndex(0)
        self.selected_user = None
        return True


    def get_data_create_tagihan(self):
        return self.dialog.get_basic_data()


    # def cek_tagihan(self, kwh_baru, username):
    #     kwh_awal = Tagihan_services.cek_kwh_terakhir(username)
    #     if kwh_awal is None:
    #         QMessageBox.warning(self.dialog, "KWh Tidak Valid",
    #                             f"KWh terakhir untuk {username} tidak ditemukan.")
    #         return False
    #     if kwh_awal >= kwh_baru:
    #         QMessageBox.warning(self.dialog, "KWh Tidak Valid",
    #                             f"KWh baru ({kwh_baru}) harus lebih besar dari KWh terakhir ({kwh_awal}).")
    #         return False
    #     return True
    

    # ======= UPDATE TAGIHAN =======
    def go_kelola_tagihan(self):
        self.window.close()
        self.kelola_tagihan = KelolaTagihanController(parent=self.window)
        self.kelola_tagihan.start()


    # def go_update_tagihan(self):
    #     # Import di dalam method untuk menghindari circular import
    #     from PyQt5.QtWidgets import QMainWindow
        
    #     self.window_table = QMainWindow()
    #     self.ui_table = Ui_UpdateTagihan()
    #     self.ui_table.setupUi(self.window_table)
        
    #     self.ui_table.controller = self  # <-- INI!
    #     print(f"Controller set: {self.ui_table.controller}")
        
    #     # Set event handler untuk tombol kembali
    #     self.ui_table.BtnLogout.clicked.connect(self.back_from_table)

    #      # Load data
    #     print("✓ Loading initial data...")
    #     self.ui_table.loadTable()
        
    #     # Tampilkan window
    #     self.window_table.show()
    #     print("go_update_tagihan() called")
    #     self.window.hide()

    # def back_from_table(self):
    #     """Kembali dari window tabel ke menu utama"""
    #     self.window_table.close()
    #     self.window.show()

    # def deleteData(self, id_tagihan):
    #     """Menghapus data tagihan berdasarkan id"""
    #     try:
    #         # Konfirmasi penghapusan
    #         reply = QMessageBox.question(
    #             self.window_table, 
    #             'Konfirmasi Hapus',
    #             f'Yakin ingin menghapus tagihan dengan ID {id_tagihan}?',
    #             QMessageBox.Yes | QMessageBox.No,
    #             QMessageBox.No
    #         )
            
    #         if reply == QMessageBox.Yes:
    #             # Panggil service untuk hapus data
    #             result = Tagihan_services.delete_tagihan(id_tagihan)
    #             if result:
    #                 QMessageBox.information(self.window_table, "Berhasil", "Tagihan berhasil dihapus")
    #             else:
    #                 QMessageBox.warning(self.window_table, "Gagal", "Gagal menghapus tagihan")
    #     except Exception as e:
    #         print(f"Error deleting tagihan: {e}")
    #         QMessageBox.critical(self.window_table, "Error", f"Terjadi kesalahan: {str(e)}")

    # def loadData(self, search="", status="", bulan="", tahun=""):
    #     """Method yang dipanggil oleh UI untuk load data"""
    #     print("=" * 60)
    #     print(f"CONTROLLER.loadData() CALLED with:")
    #     print(f"  search: '{search}'")
    #     print(f"  status: '{status}'")
    #     print(f"  bulan: '{bulan}'")
    #     print(f"  tahun: '{tahun}'")
        
    #     try:
    #         data_from_service = Tagihan_services.get_all_tagihan(
    #             username=search,
    #             status=status,
    #             bulan=bulan,
    #             tahun=tahun
    #         )
            
    #         print(f"   Service returned: {len(data_from_service)} rows")
    #         if data_from_service:
    #             print(f"   First row: {data_from_service[0]}")
            
    #         # 2. Jika service return data, format itu
    #         if data_from_service and len(data_from_service) > 0:
    #             print("\n2. Formatting data from service...")
    #             formatted_data = []
    #             for i, row in enumerate(data_from_service):  # Lihat 3 data pertama saja
    #                 print(f"   Row {i}: {row}")
                    
    #                 # Cek keys yang ada
    #                 print(f"   Keys: {list(row.keys())}")
                    
    #                 formatted_row = [
    #                     row.get('id_tagihan', 'N/A'),
    #                     row.get('username', 'N/A'),
    #                     row.get('tarif', 'N/A'),
    #                     row.get('kwh_awal', 'N/A'),
    #                     row.get('kwh_terakhir', 'N/A'),
    #                     f"Rp {row.get('total_tagihan', 0):,}",
    #                     f"Rp {row.get('total_pajak', 0):,}",
    #                     f"Rp {(row.get('total_tagihan', 0) + row.get('total_pajak', 0)):,}",
    #                     f"{row.get('bulan', '')}/{row.get('tahun', '')}",
    #                     row.get('status_tagihan', 'N/A'),
    #                     row.get('id_tagihan', '')  # untuk tombol aksi
    #                 ]
    #                 formatted_data.append(formatted_row)
    #                 print(f"   Formatted: {formatted_row}")
                
    #             print(f"\n3. Returning {len(formatted_data)} formatted rows")
    #             return formatted_data
                
    #     except Exception as e:
    #         print(f"\nERROR in loadData: {e}")
    #         import traceback
    #         traceback.print_exc()
    #         return None
