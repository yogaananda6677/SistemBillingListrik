import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from models.Admin import Admin

class AdminServices:
    @staticmethod
    def find_admin_by_username(username):
        try:
            cursor = Database.get_cursor()
            sql = """SELECT u.id_users, u.username, u.password, u.nama, u.email, u.role, a.jabatan
                        FROM users u
                     JOIN admin a ON u.id_users = a.id_user
                     WHERE u.username=%s"""
            val = (username,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result
        except Exception as e:
            print("Error fetching admin by username:", e)
            return None
        
    @staticmethod
    def create_admin(username, password, nama, email, role, jabatan):
        AdminC = Admin(username, password, nama, email, role, jabatan)
        Admin_insert = AdminC.insert_data()
        return Admin_insert
    
    @staticmethod
    def update_admin(username, password, nama, email, jabatan):

        data = AdminServices.find_admin_by_username(username)
        AdminC = Admin.from_database(data)

        AdminC.password = password
        AdminC.name = nama
        AdminC.email = email
        AdminC.jabatan = jabatan

        return AdminC.update_data()
    
    @staticmethod
    def delete_admin(username):
        data = AdminServices.find_admin_by_username(username)
        AdminC = Admin.from_database(data)

        return AdminC.delete_data()
    

    staticmethod
    def get_all_admins():
        try:
            cursor = Database.get_cursor()
            # Join users dan admin untuk ambil data lengkap
            sql = """
                SELECT u.id_users, u.nama, u.username, u.email, a.jabatan 
                FROM users u
                JOIN admin a ON u.id_users = a.id_user
                WHERE u.role = 'admin'
                ORDER BY u.id_users ASC
            """
            cursor.execute(sql)
            # Mengembalikan list of dictionaries
            results = cursor.fetchall()
            return results
        except Exception as e:
            print("Error fetching all admins:", e)
            return []

    @staticmethod
    def search_admins(keyword):
        try:
            cursor = Database.get_cursor()
            search_pattern = f"%{keyword}%"
            sql = """
                SELECT u.id_users, u.nama, u.username, u.email, a.jabatan 
                FROM users u
                JOIN admin a ON u.id_users = a.id_user
                WHERE u.role = 'admin' 
                AND (u.nama LIKE %s OR u.username LIKE %s OR u.email LIKE %s)
            """
            val = (search_pattern, search_pattern, search_pattern)
            cursor.execute(sql, val)
            
            results = cursor.fetchall()
            return results
        except Exception as e:
            print("Error searching admins:", e)
            return []
