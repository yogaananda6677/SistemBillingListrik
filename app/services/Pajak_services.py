import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Pajak import Pajak

class PajakServices:
    @staticmethod
    def get_nominal_pajak(id_pajak):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT pajak FROM pajak WHERE id_pajak=%s"""
            val = (id_pajak,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching pajak by id_pajak:", e)
            return None 
        
    def hitung_pajak(tagihan, pajak):
        return tagihan * (pajak / 100)