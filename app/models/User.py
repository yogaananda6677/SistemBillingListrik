import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import *
from app.database.connector import Database

class User:
    def __init__(self, username, password, nama, email, role=None):
        self.name = nama
        self.username = username
        self.password = password
        self.email = email
        self.role = role
        self.id_user = None

    def insert_data(self):
        try:
            cursor = Database.get_cursor()
            sql = "INSERT INTO users (username, password, nama, email, role) VALUES (%s, %s, %s, %s, %s)"
            val = (self.username, self.password, self.name, self.email, self.role)
            cursor.execute(sql, val)
            Database.commit()
            self.id_user = cursor.lastrowid
            return self.id_user
        except Exception as e:
            print("Error insert user:", e)
            return None
        
    def update_data(self):
        try:
            cursor = Database.get_cursor()
            sql = "UPDATE users SET password=%s, nama=%s, email=%s WHERE username=%s"
            val = (self.password, self.name, self.email, self.username)
            cursor.execute(sql, val)
            Database.commit()
            return True

        except Exception as e:
            print("update data user gagal" , e)
            return False
        
    def delete_data(self):
        try:
            cursor = Database.get_cursor()
            sql = "DELETE FROM users WHERE id_users=%s"
            val = (self.id_user,)
            cursor.execute(sql, val)
            Database.commit()
            return True
        except Exception as e:
            print("delete data user gagal" , e)
            return False
        
    # @classmethod
    # def fetch_all_users(cls):
    #     try:
    #         cursor = Database.get_cursor()
    #         cursor.execute("SELECT * FROM users")
    #         result = cursor.fetchall()
    #         return result
    #     except :
    #         return None
        
    @classmethod
    def from_database(cls, data):
        obj = cls(
            data["username"],
            data["password"],
            data["nama"],
            data["email"],
            data['ROLE']
        )
        obj.id_user = data["id_users"]
        return obj