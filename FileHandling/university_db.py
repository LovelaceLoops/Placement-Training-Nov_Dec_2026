import mysql.connector
from mysql.connector import Error 

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Mrunal@1311",
        database = "university_db"
    )
    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to SQL")

        # #Add a row in the courses table
        # insert_query = """insert into courses(course_id,course_name,credits)values(%s,%s,%s)"""
        # values = (21,"Computation",4)
        # cursor.execute(insert_query,values)
        # connection.commit()

        
except Error as e:
    print(f"Error occured - {e}")


finally: 
    if connection is not locals and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")
