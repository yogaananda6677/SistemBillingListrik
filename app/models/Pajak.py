import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database

class Pajak:
    @staticmethod
    def insert_data(id_daya, pajak):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO pajak (id_daya, pajak) VALUES (%s, %s)"
            val = (id_daya, pajak)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert pajak:", e)
            return None
        
    @staticmethod
    def update_data(id_pajak, id_daya, pajak):
        try:
            cursor = Database.get_cursor()
            sql = """UPDATE pajak 
                    SET id_daya = %s, pajak = %s
                    WHERE id_pajak = %s"""
            cursor.execute(sql, (id_daya, pajak, id_pajak))
            Database.commit()

            return cursor.rowcount > 0  # True jika ada row yang ter-update
        except Exception as e:
            print("Error update pajak:", e)
            return False
        
    @staticmethod
    def delete_data(id_pajak):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM pajak WHERE id_pajak = %s"
            cursor.execute(sql, (id_pajak,))    
            Database.commit()
            return cursor.rowcount > 0  # True jika sukses menghapus
        except Exception as e:
            print("Error delete pajak:", e)
            return False
        
    @staticmethod
    def select_all():
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM pajak"
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all pajak:", e)
            return None


