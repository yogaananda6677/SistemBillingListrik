import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from app.models.User import User


class Pelanggan(User):
    def __init__(self, username, password, nama, email, role, id_daya, jenis_pelanggan="non-subsidi", kwh_terakhir=0):
        super().__init__(username, password, nama, email, role)
        self.id_daya = id_daya
        self.jenis_pelanggan = jenis_pelanggan
        self.kwh_terakhir = kwh_terakhir
        self.id_pelanggan = None
        self.id_user = None

    def insert_data(self):
        try:
            id_user = super().insert_data()
            cursor = Database.get_cursor()
            sql = "INSERT INTO pelanggan (id_user, id_daya, jenis_pelanggan, kwh_terakhir) VALUES (%s, %s, %s, %s)"
            val = (id_user, self.id_daya, self.jenis_pelanggan, self.kwh_terakhir)
            cursor.execute(sql, val)
            Database.commit()
            self.id_pelanggan = cursor.lastrowid
            return self.id_pelanggan
        except Exception as e:
            print("Error insert pelanggan:", e)
            return None
    
    def update_data(self):
        try:
            super().update_data()
            cursor = Database.get_cursor()
            print("Pel :", self.id_pelanggan)
            sql = "UPDATE pelanggan SET id_daya=%s, jenis_pelanggan=%s, kwh_terakhir=%s WHERE id_pelanggan=%s"
            val = (self.id_daya, self.jenis_pelanggan, self.kwh_terakhir, self.id_pelanggan)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except:
            return False
        
    def delete_data(self):
        try:
            super().delete_data()
            cursor = Database.get_cursor()
            sql = "DELETE FROM pelanggan WHERE id_pelanggan=%s"
            val = (self.id_pelanggan,)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("error saat delete pelanggan" , e)
            return False
        
    # @classmethod
    # def fetch_all(cls):
    #     """Ambil semua pelanggan"""
    #     try:
    #         cursor = Database.get_cursor()
    #         cursor.execute("SELECT * FROM pelanggan")
    #         return cursor.fetchall()
    #     except Exception as e:
    #         print("Error fetch pelanggan:", e)
    #         return None

