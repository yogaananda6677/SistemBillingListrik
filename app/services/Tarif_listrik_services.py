import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Pajak import Pajak

class TarifListrikServices:
    @staticmethod
    def get_nominal_tarif(id_tarif):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT id_tarif, hargaPerKwh FROM tarif_listrik WHERE id_daya=%s"""
            val = (id_tarif,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching tarif by id_tarif:", e)
            return None 
        
    # def hitung_tarif(tagihan, tarif):
    #     return tagihan * tarif
