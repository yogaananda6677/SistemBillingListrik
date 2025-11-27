import sys, os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.database.connector import Database
from app.models.User import User
from app.session.session_manager import Session


class UserServices:
    @staticmethod
    def find_by_username(username):
        try:
            cursor = Database.get_cursor()
            sql = "SELECT * FROM users WHERE username =  %s"
            val = (username,)
            cursor.execute(sql, val)
            result = cursor.fetchone()
            return result

        except Exception as e:
            print("Error Check User:", e)
            return False


    @staticmethod
    def login(username, password):
        data = UserServices.find_by_username(username)
        print(data)
        if not data:
            return None
        
        password_database = data['password']
        if password_database == password:
            user = User.from_database(data)
            Session.login(user)
            return True
        
        # print(Session.get_user())

    @staticmethod
    def cek_username(username):
        data = UserServices.find_by_username(username)
        if not data:
            return None
        
        return True


    


        
# test = UserServices.find_by_username("test4")
# print(test)
UserServices.login('test4' , 'pass123')