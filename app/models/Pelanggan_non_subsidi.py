import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from app.models.Pelanggan import Pelanggan
        
        
class PelangganNonSubsidi(Pelanggan):
    def __init__(self, username, password, nama, email, role='pelanggan', id_daya=None, jenis_pelanggan="non-subsidi", kwh_terakhir=0, pajak=None):
        super().__init__(username, password, nama, email, role, id_daya, jenis_pelanggan, kwh_terakhir)
        self.pajak = pajak
        self.id_pelanggan = None

    def insert_data(self):
        try:
            id_pelanggan = super().insert_data()
            cursor = Database.get_cursor()
            sql = "INSERT INTO pelanggan_non_subsidi (id_pelanggan, id_pajak) VALUES (%s, %s)"
            val = (id_pelanggan, self.pajak)
            cursor.execute(sql, val)
            Database.commit()
            return id_pelanggan
        except Exception as e:
            print("Error inserting pelanggan non-subsidi:", e)
            return False
        
    def update_data(self):
        try:
            super().update_data()
            cursor = Database.get_cursor()
            sql = "UPDATE pelanggan_non_subsidi SET id_pajak=%s WHERE id_pelanggan=%s"
            val = (self.pajak, self.id_pelanggan)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e: 
            print("Error updating pelanggan non-subsidi:", e)
            return False
        
    def delete_data(self):
        try:
            super().delete_data()
            cursor = Database.get_cursor()
            sql = "DELETE FROM pelanggan_non_subsidi WHERE id_pelanggan=%s"
            val = (self.id_pelanggan,)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("error saat delete pelanggan_non_subsidi" , e)
            return False
        
    @classmethod
    def from_database(cls, data):
        # print(data)
        obj = cls(
            data["username"],
            data["password"],
            data["nama"],
            data["email"],
            "pelanggan",
            data["id_daya"],
            "subsidi",
            data["kwh_terakhir"],
            data["id_pajak"]
        )
        obj.id_user = data["id_users"]
        obj.id_pelanggan = data["id_pelanggan"]
        return obj


# pelanggan = Pelanggan("test4", "pass123", "Test User", "test@gmail.com" , 'admin', 1, "subsidi", 100)
# print(pelanggan.__dict__)
# print(pelanggan.insert_data())
# print(Pelanggan.fetch_all())