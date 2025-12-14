import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database

class TarifListrik:
    @staticmethod
    def insert_data(id_daya, hargaPerKwh):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO tarif_listrik (id_daya, hargaPerKwh) VALUES (%s, %s)"
            val = (id_daya, hargaPerKwh)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert pelanggan:", e)
            return None
        
    @staticmethod
    def update_data(hargaPerKwh_baru , id_tarif):
        try:
            cursor = Database.get_cursor()
            sql = """UPDATE tarif_listrik 
                    SET hargaPerKwh = %s 
                    WHERE id_tarif = %s"""
            cursor.execute(sql, (hargaPerKwh_baru, id_tarif))
            Database.commit()

            return cursor.rowcount > 0  # True jika ada row yang ter-update
        except Exception as e:
            print("Error update tarif listrik:", e)
            return False
        
    @staticmethod
    def delete_data(id_tarif):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM tarif_listrik WHERE id_tarif = %s"
            cursor.execute(sql, (id_tarif,))
            Database.commit()
            return cursor.rowcount > 0  # True jika sukses menghapus
        except Exception as e:
            print("Error delete tarif listrik:", e)
            return False
        
    @staticmethod
    def select_all():
        try:    
            cursor = Database.get_cursor()
            sql = "SELECT id_tarif, concat(d.daya , '-' ,d.jenis_daya) AS daya, hargaPerKwh FROM tarif_listrik t, daya d WHERE t.id_daya = d.id_daya "
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all tarif listrik:", e)
            return None
        

    @staticmethod
    def get_by_id(id_tarif):
        try:
            cursor = Database.get_cursor()
            sql = "SELECT id_tarif, concat(d.daya , '-' ,d.jenis_daya) AS daya, hargaPerKwh FROM tarif_listrik t, daya d WHERE t.id_daya = d.id_daya AND t.id_tarif = %s"
            cursor.execute(sql, (id_tarif,))
            return cursor.fetchone()
        except Exception as e:
            print("Error fetching tarif listrik by id:", e)
            return None


