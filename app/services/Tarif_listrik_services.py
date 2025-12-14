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
    
    @staticmethod
    def check_daya_exists(id_daya):
        try:
            cursor = Database.get_cursor()
            # Cukup cek apakah ada baris yang punya id_daya tersebut
            sql = "SELECT id_tarif FROM tarif_listrik WHERE id_daya = %s"
            cursor.execute(sql, (id_daya,))
            
            # Menggunakan fetchone() lebih hemat memori daripada fetchall()
            result = cursor.fetchone()
            
            # Jika result ada isinya (tidak None), berarti SUDAH ADA (True)
            if result:
                return True
            else:
                return False
                
        except Exception as e:
            print("Error check daya exists:", e)
            return False
    # def hitung_tarif(tagihan, tarif):
    #     return tagihan * tarif
