import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from app.models.User import User


class Admin(User):
    def __init__(self, username, password, nama, email, role="admin", jabatan=None):
        super().__init__(username, password, nama, email, role)
        self.jabatan = jabatan
        self.id_user = None

    def insert_data(self):
        try:
            id_user = super().insert_data()
            cursor = Database.get_cursor()
            sql = "INSERT INTO admin (id_user, jabatan) VALUES (%s, %s)"
            print("id_user admin" , self.id_user)
            val = (id_user, self.jabatan)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error insert admin:", e)
            return None
    
    def update_data(self):
        try:
            super().update_data()
            cursor = Database.get_cursor()
            sql = "UPDATE admin SET jabatan=%s WHERE id_user = %s"
            val = (self.jabatan,self.id_user)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("Error udpate admin:", e)
            return False
        
    def delete_data(self):
        try:
            super().delete_data()
            cursor = Database.get_cursor()
            sql = "DELETE FROM admin WHERE id_user=%s"
            val = (self.id_user,)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("error saat delete admin" , e)
            return False
        
    @classmethod
    def fetch_all(cls):
        """Ambil semua pelanggan"""
        try:
            cursor = Database.get_cursor()
            cursor.execute("SELECT * FROM pelanggan")
            return cursor.fetchall()
        except Exception as e:
            print("Error fetch pelanggan:", e)
            return None
        
    @classmethod
    def from_database(cls, data):
        obj = cls(
            data["username"],
            data["password"],
            data["nama"],
            data["email"],
            "admin",
            data["jabatan"],
        )
        obj.id_user = data["id_users"]
        return obj
        
        