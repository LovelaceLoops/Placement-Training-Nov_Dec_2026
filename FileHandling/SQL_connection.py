import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Mrunal@1311",
        database = "employeedb"
    )

    if connection.is_connected():
        print("Connected to MySql")
        cursor = connection.cursor()
        # insert_query1 = """INSERT INTO Employees(FirstName, LastName, Email,
        #                    Salary, Gender, DepartmentID)
        #                    VALUES('Virat','Kohli','V@abc.com',1000000,'M',1)"""
        # cursor.execute(insert_query1)
        # connection.commit()
        insert_query = """INSERT INTO Departments(DepartmentID,DepartmentName,Location)
                            VALUES(%s,%s,%s)"""
        values = (7,"Litigations","Kolkata")
        cursor.execute(insert_query,values)
        connection.commit()


except Error as e:
    print(f"Error occured: {e}")

finally:
    if connection is not locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")
