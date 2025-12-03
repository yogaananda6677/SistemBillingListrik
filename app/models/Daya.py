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
    def select_all():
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
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching daya filtered:", e)
            return []
