import sql_connection as sql
import Nameregister
import csv_wr as wr
def main():
        print("STUDENT REGISTER")
        details = Nameregister.name_register()
        #wr.csv_appender('students_name_temp.csv',details)
        #detail_for_sql_obj = wr.csv_reader('students_name_temp.csv')
        #detail_for_sql_list = wr.csv_lister(detail_for_sql_obj)
        executer = sql.student_table(details)
        executer.create_table()
        executer.sql_insert()
while True:
    while True:
        print("to stop - #stop\nto add - #add")
        command = input("enter a command:")
        if command == "#stop":
            break
        elif command == "#add":
            main()
        else:
            print("INVALID COMMAND")