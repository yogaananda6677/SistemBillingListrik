import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database

class Diskon:
    @staticmethod
    def insert_data(id_daya, diskon):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO diskon (id_daya, diskon) VALUES (%s, %s)"
            val = (id_daya, diskon)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert diskon:", e)
            return None
        
    @staticmethod
    def update_data(diskon, id_diskon):
        try:
            cursor = Database.get_cursor()
            sql = """UPDATE diskon 
                    SET diskon = %s
                    WHERE id_diskon = %s"""                     
            cursor.execute(sql, (diskon, id_diskon))
            Database.commit()

            return cursor.rowcount > 0  # True jika ada row yang ter-update
        except Exception as e:
            print("Error update diskon:", e)
            return False
        
    @staticmethod
    def delete_data(id_diskon):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM diskon WHERE id_diskon = %s"
            cursor.execute(sql, (id_diskon,))    
            Database.commit()
            return cursor.rowcount > 0  # True jika sukses menghapus
        except Exception as e:
            print("Error delete diskon:", e)
            return False
        
    @staticmethod
    def select_all():
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM diskon"
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all diskon:", e)
            return None
        
    @staticmethod
    def get_all_data():
        try:
            cursor = Database.get_cursor()
            sql = "SELECT id_diskon, concat(d.daya , '-' ,d.jenis_daya) AS daya, diskon FROM diskon t, daya d WHERE t.id_daya = d.id_daya "
            cursor.execute(sql)
            return cursor.fetchall()
        except Exception as e:
            print("Error fetching all diskon:", e)
            return None

    @staticmethod
    def get_by_id(id_diskon):
        try:
            cursor = Database.get_cursor()
            sql = "SELECT id_diskon, concat(d.daya , '-' ,d.jenis_daya) AS daya, diskon FROM diskon t, daya d WHERE t.id_daya = d.id_daya AND t.id_diskon = %s"
            cursor.execute(sql, (id_diskon,))
            return cursor.fetchone()
        except Exception as e:
            print("Error fetching diskon by id:", e)
            return None

