import mysql.connector

def db_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='admin',
        database='ktm_db',
        ssl_disabled=False
    )
    return conn
