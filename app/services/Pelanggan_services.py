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
        id_pelanggan = data['id_pelanggan']
        id_daya = data['id_daya']
        # print(id_pelanggan, id_daya)
        return id_pelanggan, id_daya
    
    @staticmethod
    def cek_jenis_pelanggan(jenis_pelanggan):
        if jenis_pelanggan == 'subsidi':
            return True
        elif jenis_pelanggan == 'non-subsidi':
            return False

    @staticmethod
    def get_all_pelanggan():
        try:
            cursor = Database.get_cursor()
            # Ambil detail pelanggan + Info User + Info Daya
            sql = """
                SELECT 
                    p.id_pelanggan,
                    u.nama,
                    u.username,
                    u.email,
                    CONCAT(d.daya, ' VA - ', d.jenis_daya) AS info_daya,
                    p.kwh_terakhir
                FROM pelanggan p
                JOIN users u ON p.id_user = u.id_users
                JOIN daya d ON p.id_daya = d.id_daya
                ORDER BY p.id_pelanggan ASC
            """
            cursor.execute(sql)
            
  
            results = cursor.fetchall()
            return results
        except Exception as e:
            print("Error fetching pelanggan:", e)
            return []

    @staticmethod
    def search_pelanggan(keyword):
        try:
            cursor = Database.get_cursor()
            search = f"%{keyword}%"
            sql = """
                SELECT 
                    p.id_pelanggan,
                    u.nama,
                    u.username,
                    u.email,
                    CONCAT(d.daya, ' VA - ', d.jenis_daya) AS info_daya,
                    p.kwh_terakhir
                FROM pelanggan p
                JOIN users u ON p.id_user = u.id_users
                JOIN daya d ON p.id_daya = d.id_daya
                WHERE u.nama LIKE %s OR u.username LIKE %s
                ORDER BY p.id_pelanggan ASC
            """
            cursor.execute(sql, (search, search))
            

            results = cursor.fetchall()
            return results
        except Exception as e:
            print("Error searching pelanggan:", e)
            return []

