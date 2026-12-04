import mysql
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Mrunal@1311"
    )
    if connection.is_connected():
        print("Mysql connected")
        cursor = connection.cursor()

    create_db = "create database cafe_db"
    cursor.execute(create_db)
    connection.commit()


except Error as e:
    print(f"Error occured - {e}")

finally:
    if connection is not locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed") 

