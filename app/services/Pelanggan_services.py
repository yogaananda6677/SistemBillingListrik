import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Pelanggan import Pelanggan


class PelangganServices:

    @staticmethod
    def find_pelanggan_by_username(username):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT u.id_users, u.username, u.password, u.nama, u.email, u.role, p.id_pelanggan, p.id_daya, p.kwh_terakhir
                     FROM users u
                     JOIN pelanggan p ON u.id_users = p.id_user
                     WHERE u.username=%s"""
            val = (username,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching pelanggan by username:", e)
            return None

    @staticmethod
    def get_kwh_terakhir(username):
        data = PelangganServices.find_pelanggan_by_username(username)
        return data['kwh_terakhir']

    @staticmethod
    def get_id_pelanggan_id_daya(username):
        data = PelangganServices.find_pelanggan_by_username(username)
        return data['id_pelanggan'], data['id_daya']
    
    @staticmethod
    def cek_jenis_pelanggan(jenis_pelanggan):
        if jenis_pelanggan == 'subsidi':
            return True
        elif jenis_pelanggan == 'non-subsidi':
            return False



