import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Pajak import Pajak

class DiskonServices:
    @staticmethod
    def get_nominal_diskon(id_diskon):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT diskon FROM diskon WHERE id_diskon=%s"""
            val = (id_diskon,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching diskon by id_diskon:", e)
            return None 
        
    def hitung_diskon(tagihan, diskon):
        return tagihan * (diskon / 100)
