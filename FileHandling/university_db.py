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

        # Add multiple rows in enrollements table
        # insertmany_query = """insert into students(student_id,student_name,gender,city,
        #                     dept_id,addmission_year)
        #                     values(%s,%s,%s,%s,%s,%s)"""
        # values = [
        #     (126,"Mrunal","Female","Mumbai",1,2024),
        #     (127,"Kartik","Male","Mumbai",1,2024),
        #     (128,"Pranay","Male","Mumbai",1,2024)
        # ]
        # cursor.executemany(insertmany_query,values)
        # connection.commit()

        # #Update query
        # update_query = """update students set city = "Banglore"
        #                     where student_id = 128 """
        # cursor.execute(update_query)
        # connection.commit()

        # #Delete query
        # delete_query = """delete from students
        #                     where student_id = 128"""
        # cursor.execute(delete_query)
        # connection.commit()

        # #Select query
        # cursor.execute("select * from students")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        # #Orderby Query
        # cursor.execute("""select * from students
        #                     order by student_name""")
        # myresult = cursor.fetchall()
        # for data in myresult:
        #     print(data)

        #Join query
        cursor.execute("""select s.student_name,d.dept_name
                            from students s 
                            right join departments d
                            on s.dept_id=d.dept_id;""")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)


except Error as e:
    print(f"Error occured - {e}")


finally: 
    if connection is not locals and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")
