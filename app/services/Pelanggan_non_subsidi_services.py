import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Pelanggan_non_subsidi import PelangganNonSubsidi

class PelangganNonSubsidiServices:
    @staticmethod
    def create_pelanggan_non_subsidi(username, password, nama, email, role, id_daya):

        pajakDict = PelangganNonSubsidiServices.CreatePickPajak(id_daya)
                # Safe handling
        if pajakDict is None:
            pajak = 0
        else:
            pajak = pajakDict.get('id_pajak', 0) or 0

        pelanggan_non_subsidi = PelangganNonSubsidi(username, password, nama, email, role, id_daya, "non-subsidi", id_daya, pajak)
        pelanggan_insert = pelanggan_non_subsidi.insert_data()
        return pelanggan_insert
    


    
    @staticmethod
    def CreatePickPajak(id_daya):
        try:
            cursor = Database.get_cursor()
            sql = "SELECT id_pajak FROM pajak WHERE id_daya = %s"
            val = (id_daya,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching id_pajak:", e)
            return None
    
    @staticmethod
    def get_all_pelanggan_non_subsidi():
        try:
            cursor = Database.get_cursor()
            sql = """SELECT u.username, u.nama, u.email, p.id_daya, ps.id_pajak
                     FROM users u
                     JOIN pelanggan p ON u.id_users = p.id_user
                     JOIN pelanggan_non_subsidi ps ON p.id_pelanggan = ps.id_pelanggan"""
            cursor.execute(sql)
            result = cursor.fetchall()
            return result
        except Exception as e:
            print("Error fetching pelanggan non-subsidi:", e)
            return None
        

    @staticmethod
    def find_pelanggan_non_subsidi_by_username(username):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT u.id_users, u.username, u.password, u.nama, u.email, u.role, p.id_pelanggan, p.id_daya, p.kwh_terakhir, ps.id_pajak
                     FROM users u
                     JOIN pelanggan p ON u.id_users = p.id_user
                     JOIN pelanggan_non_subsidi ps ON p.id_pelanggan = ps.id_pelanggan
                     WHERE u.username=%s"""
            val = (username,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching pelanggan non-subsidi by username:", e)
            return None
        
    @staticmethod
    def update_pelanggan_non_subsidi(username, password, nama, email, id_daya, pajak):

        data = PelangganNonSubsidiServices.find_pelanggan_non_subsidi_by_username(username)
        pelanggan = PelangganNonSubsidi.from_database(data)

        pelanggan.password = password
        pelanggan.name = nama
        pelanggan.email = email
        pelanggan.id_daya = id_daya
        pelanggan.diskon = pajak

        return pelanggan.update_data()
    
    @staticmethod
    def delete_pelanggan_non_subsidi(username):
        data = PelangganNonSubsidiServices.find_pelanggan_non_subsidi_by_username(username)
        pelanggan = PelangganNonSubsidi.from_database(data)

        return pelanggan.delete_data()
    
    @staticmethod
    def get_pajak(username):
        data = PelangganNonSubsidiServices.find_pelanggan_non_subsidi_by_username(username)
        if data:
            return data['id_pajak'] 
        return None

# print(PelangganNonSubsidiServices.get_pajak("yogaananda22"))



