from PyQt5.QtWidgets import QWidget
from app.views.form_register_pelanggan import Ui_Form
from app.models.Daya import Daya

class FormRegisterPelanggan(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        # Set initial combo values
        self.ui.getJenisPelanggan()

        # Connect change event
        self.ui.PickRole.currentTextChanged.connect(self.onJenisChanged)

        # Load initial daya
        self.onJenisChanged()
    def get_additional_data(self):
        return {
            "jenis_pelanggan": self.ui.PickRole.currentText(),
            "id_daya": self.ui.PickRole_3.currentData(),
        }
    def onJenisChanged(self):
            jenis = self.ui.PickRole.currentText()
            self.getDaya(jenis)

    def getDaya(self, jenis):
        data = Daya.select_by_jenis(jenis)
        self.ui.PickRole_3.clear()
        for d in data:
            label = f"{d['daya']} - {d['jenis_daya']}"
            self.ui.PickRole_3.addItem(label, d['id_daya'])
