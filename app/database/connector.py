import mysql.connector

class Database:
    connection = None

    @classmethod
    def connect(cls):
        if cls.connection is None:
            cls.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root123",
                database="project_pbo_oop"
            )
        return cls.connection

    @classmethod
    def get_cursor(cls):
        conn = cls.connect()
        return conn.cursor(buffered=True, dictionary=True)  # hasil jadi dict

    @classmethod
    def commit(cls):
        if cls.connection:
            cls.connection.commit()
