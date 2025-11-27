import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
# from app.models.Pelanggan import Pelanggan
# from app.models.Tarif_listrik import TarifListrik


class Tagihan:
    @staticmethod
    def insert_data(id_pelanggan, id_tarif, kwh_awal, kwh_terakhir, tagihan, total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO tagihan (id_pelanggan, id_tarif, kwh_awal, kwh_terakhir, tagihan,total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
            val = (id_pelanggan, id_tarif, kwh_awal, kwh_terakhir, tagihan,total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert tagihan:", e)
            return None
        
    @staticmethod
    def update_data(id_tagihan, id_pelanggan, id_tarif, kwh_awal, kwh_terakhir, tagihan,total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan):
        try:
            cursor = Database.get_cursor()
            sql = """UPDATE tagihan 
                    SET id_pelanggan = %s, id_tarif = %s, kwh_awal = %s, kwh_terakhir = %s, tagihan = %s, total_pajak = %s, total_diskon = %s, total_tagihan = %s, bulan = %s, tahun = %s, status_tagihan = %s
                    WHERE id_tagihan = %s"""
            cursor.execute(sql, (id_pelanggan, id_tarif, kwh_awal, kwh_terakhir, tagihan,total_pajak, total_diskon, total_tagihan, bulan, tahun, status_tagihan, id_tagihan))   
            Database.commit()

            return cursor.rowcount > 0  # True jika ada row yang ter-update
        except Exception as e:
            print("Error update tagihan:", e)
            return False
        
    @staticmethod
    def delete_data(id_tagihan):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM tagihan WHERE id_tagihan = %s"
            cursor.execute(sql, (id_tagihan,))    
            Database.commit()
            return cursor.rowcount > 0  # True jika sukses menghapus
        except Exception as e:
            print("Error delete pajak:", e)
            return False
        
    @staticmethod
    def select_all():
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM tagihan"
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all tagihan:", e)
            return None

    

