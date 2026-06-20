import mysql.connector
import csv
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mar!9842"
)

cursor = conn.cursor()
try:
    cursor.execute("""SHOW DATABASES""")
    a = cursor.fetchall()
    for x in a:
        print(x)
finally:
    cursor.close
    conn.close
class student_table:
    def __init__(self,data):
        self.data = data
    def create_table(self):
        try:
            cursor.execute("USE msplearn")
            cursor.execute("""CREATE TABLE IF NOT EXISTS students_detail(
                        register_no INT PRIMARY KEY,
                        name VARCHAR(255),
                        age INT,
                        date_of_birth VARCHAR(255),
                        email_id VARCHAR(255) UNIQUE,
                        password VARCHAR(255))""")
        finally:
            pass
            #cursor.close()
            #conn.close()SS
        
    def sql_insert(self):
        try:
            cursor.execute("""INSERT INTO students_detail (register_no,name,age,date_of_birth,email_id,password) VALUES (%s, %s, %s, %s, %s, %s)""",self.data)
            conn.commit()
            print("completed")
        finally:
            cursor.close()
            conn.close()
        
