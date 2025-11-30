import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Pelanggan_subsidi import PelangganSubsidi

class PelangganSubsidiServices:
    @staticmethod
    def create_pelanggan_subsidi(username, password, nama, email, role, id_daya):
        diskonDict = PelangganSubsidiServices.CreatePickDiskon(id_daya)
                # Safe handling
        if diskonDict is None:
            diskon = 0
        else:
            diskon = diskonDict.get('id_diskon', 0) or 0
        pelanggan_subsidi = PelangganSubsidi(username, password, nama, email, role, id_daya, "subsidi", id_daya, diskon)
        pelanggan_insert = pelanggan_subsidi.insert_data()
        return pelanggan_insert
    
    @staticmethod
    def get_all_pelanggan_subsidi():
        try:
            cursor = Database.get_cursor()
            sql = """SELECT u.username, u.nama, u.email, p.id_daya, ps.id_diskon
                     FROM users u
                     JOIN pelanggan p ON u.id_user = p.id_user
                     JOIN pelanggan_subsidi ps ON p.id_pelanggan = ps.id_pelanggan"""
            cursor.execute(sql)
            result = cursor.fetchall()
            return result
        except Exception as e:
            print("Error fetching pelanggan subsidi:", e)
            return None
        
    @staticmethod
    def CreatePickDiskon(id_daya):
        cursor = Database.get_cursor()
        sql = "SELECT id_diskon FROM diskon WHERE id_daya = %s"
        val = (id_daya , )
        cursor.execute(sql, val)
        result = cursor.fetchone()
        return result


        

    @staticmethod
    def find_pelanggan_subsidi_by_username(username):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT u.id_users, u.username, u.password, u.nama, u.email, u.role, p.id_pelanggan, p.id_daya, p.kwh_terakhir, ps.id_diskon
                     FROM users u
                     JOIN pelanggan p ON u.id_users = p.id_user
                     JOIN pelanggan_subsidi ps ON p.id_pelanggan = ps.id_pelanggan
                     WHERE u.username=%s"""
            val = (username,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching pelanggan subsidi by username:", e)
            return None
        
    @staticmethod
    def update_pelanggan_subsidi(username, password, nama, email, id_daya, diskon):

        data = PelangganSubsidiServices.find_pelanggan_subsidi_by_username(username)
        pelanggan = PelangganSubsidi.from_database(data)

        pelanggan.password = password
        pelanggan.name = nama
        pelanggan.email = email
        pelanggan.id_daya = id_daya
        pelanggan.diskon = diskon

        return pelanggan.update_data()
    
    @staticmethod
    def delete_pelanggan_subsidi(username):
        data = PelangganSubsidiServices.find_pelanggan_subsidi_by_username(username)
        pelanggan = PelangganSubsidi.from_database(data)

        return pelanggan.delete_data()


    def get_diskon(username):
        try:
            data = PelangganSubsidiServices.find_pelanggan_subsidi_by_username(username)
            return data['id_diskon']
        except Exception as e:
            print("Error fetching diskon:", e)
            return None 
    