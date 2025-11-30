# services/register_service.py

class RegisterService:
    """
    Service untuk menampung data register sementara
    dan menyimpannya ke database
    """

    def __init__(self):
        # dictionary untuk menyimpan data sementara
        self.data = {}

    def set_basic_data(self, nama, email, username, password, role):
        """
        Menyimpan data dari form register awal
        """
        self.data.update({
            "nama": nama,
            "email": email,
            "username": username,
            "password": password,
            "role": role
        })


    def set_additional_data(self, **kwargs):
        """
        Menyimpan data tambahan dari form lanjutan
        Contoh: daya_listrik, alamat, dsb
        """
        self.data.update(kwargs)

    

    def get_all_data(self):
        """
        Mengembalikan semua data register yang sudah dikumpulkan
        """
        return self.data

    # def save_to_db(self):
    #     """
    #     Simpan data ke database
    #     Contoh: panggil model UserModel / PelangganModel
    #     """
    #     from models.user_model import UserModel  # contoh model
    #     # insert ke database (UserModel bisa handle role berbeda)
    #     UserModel.insert(self.data)
    #     print("Data berhasil disimpan ke database:", self.data)
