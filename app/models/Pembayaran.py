import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from app.models.Tagihan import Tagihan


class Pembayaran:
    @staticmethod
    def bayar_tagihan(id_tagihan, metode_pembayaran):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO pembayaran (id_tagihan, metode_pembayaran) VALUES (%s, %s)"
            val = (id_tagihan, metode_pembayaran)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert pembayaran:", e)
            return None
        
    def riwayat_pembayaran(id_pelanggan):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT p.*, t.tagihan, t.total_tagihan FROM pembayaran p JOIN tagihan t ON p.id_tagihan = t.id_tagihan WHERE p.id_pelanggan = %s"""
            val = (id_pelanggan,)
            cursor.execute(sql, val)
            result = cursor.fetchall()
            return result
        except Exception as e:
            print("Error fetching riwayat pembayaran:", e)
            return None
        
    
               
   