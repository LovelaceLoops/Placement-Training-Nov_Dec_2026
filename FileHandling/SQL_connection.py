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
        insert_query1 = """INSERT INTO Employees(FirstName, LastName, Email,
                           Salary, Gender, DepartmentID)
                           VALUES('Virat','Kohli','V@abc.com',1000000,'M',1)"""
       
        insert_query2 = """INSERT INTO Departments(DepartmentID,DepartmentName,Location)
                            VALUES(%s,%s,%s)"""
        values = (7,"Litigations","Kolkata")

        insert_query3 = """INSERT INTO Departments(DepartmentID,DepartmentName,Location)
                           VALUES(%s,%s,%s)"""
        values = [
            (8,"Social Media","Hyderabad"),
            (9,"PR","Kolkata"),
            (10,"NGO","Mumbai")
        ]
        cursor.executemany(insert_query3,values)
        connection.commit()

        update_query = """UPDATE departments 
                            SET location = "Banglore" 
                            WHERE DepartmentID = 10"""
        cursor.execute(update_query)
        connection.commit()

        delete_query_parent = """DELETE FROM employee_project
                            WHERE EmployeeID = 1"""
        cursor.execute(delete_query_parent)
        connection.commit()

        delete_query_child = """DELETE FROM employee_project
                                    WHERE EmployeeID = 1"""
        cursor.execute(delete_query_child)
        connection.commit()

        cursor.execute("SELECT * FROM departments")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

        cursor.execute("Select * from employees order by firstname")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

        cursor.execute("""select e.FirstName,ep.EmployeeID
                            from Employees e
                            inner join Employee_Project ep
                            on e.EmployeeID = ep.EmployeeID""")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


except Error as e:
    print(f"Error occured: {e}")

finally:
    if connection is not locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")
