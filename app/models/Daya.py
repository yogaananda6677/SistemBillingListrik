import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database

class Daya:
    @staticmethod
    def insert_data(daya, jenisDaya):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO daya (daya, jenis_daya) VALUES (%s, %s)"
            val = (daya, jenisDaya)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert daya:", e)
            return None
        
    @staticmethod
    def update_data(daya, jenis_daya, id_daya):
        try:
            cursor = Database.get_cursor()
            sql = """UPDATE daya 
                    SET daya = %s , jenis_daya = %s
                    WHERE id_daya = %s"""
            cursor.execute(sql, (daya, jenis_daya, id_daya))
            Database.commit()

            return cursor.rowcount > 0  # True jika ada row yang ter-update
        except Exception as e:
            print("Error update daya:", e)
            return False
        
    @staticmethod
    def delete_data(id_daya):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM daya WHERE id_daya = %s"
            cursor.execute(sql, (id_daya,))
            Database.commit()
            return cursor.rowcount > 0  # True jika sukses menghapus
        except Exception as e:
            print("Error delete daya:", e)
            return False
        
    @staticmethod
    def get_all_data():
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM daya"
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all daya:", e)
            return None


    @staticmethod
    def select_by_jenis(jenis):
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM daya WHERE jenis_daya = %s"
            cursor.execute(sql, (jenis,))
            return cursor.fetchone()
        except Exception as e:
            print("Error fetching daya filtered:", e)
            return []
        
    @staticmethod
    def get_by_id(id_daya):
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM daya WHERE id_daya = %s"
            cursor.execute(sql, (id_daya,))
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching daya by ID:", e)
            return None

    @staticmethod
    def get_daya_belum_ada_tarif():
        try:
            cursor = Database.get_cursor()
            # Logika: Gabungkan Daya dengan Tarif.
            # Jika di tabel Tarif hasilnya NULL (kosong), berarti daya itu belum dipakai.
            sql = """
            SELECT d.id_daya, d.daya, d.jenis_daya
            FROM daya d
            LEFT JOIN tarif_listrik t ON d.id_daya = t.id_daya
            WHERE t.id_tarif IS NULL
            """
            cursor.execute(sql)
            results = cursor.fetchall()

            return results
            
        except Exception as e:
            print("Error fetching unused daya:", e)
            return []
        

    @staticmethod
    def get_daya_belum_ada_diskon():
        try:
            cursor = Database.get_cursor()
            # Logika: Gabungkan Daya dengan Tarif.
            # Jika di tabel Tarif hasilnya NULL (kosong), berarti daya itu belum dipakai.
            sql = """
            SELECT d.id_daya, d.daya, d.jenis_daya
            FROM daya d
            LEFT JOIN diskon t ON d.id_daya = t.id_daya
            WHERE t.id_diskon IS NULL AND
            jenis_daya = 'subsidi'
            """
            cursor.execute(sql)
            results = cursor.fetchall()

            return results
            
        except Exception as e:
            print("Error fetching unused daya:", e)
            return []
        
    @staticmethod
    def get_daya_belum_ada_pajak():
        try:
            cursor = Database.get_cursor()
            # Logika: Gabungkan Daya dengan Tarif.
            # Jika di tabel Tarif hasilnya NULL (kosong), berarti daya itu belum dipakai.
            sql = """
            SELECT d.id_daya, d.daya, d.jenis_daya
            FROM daya d
            LEFT JOIN pajak t ON d.id_daya = t.id_daya
            WHERE t.id_pajak IS NULL AND
            jenis_daya = 'non-subsidi'
            """
            cursor.execute(sql)
            results = cursor.fetchall()

            return results
            
        except Exception as e:
            print("Error fetching unused daya:", e)
            return []