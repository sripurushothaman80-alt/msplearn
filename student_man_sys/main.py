import operations as op
import student_detailer_collecter as col
def main():
    key = ["ID_no","First_Name","Last_name","Date_of_Birth","Email_id","ph_no"]
    students = op.file_opener()
    while True:
        print("""\tTo Add student,#add
        To view students ,#students
        TO update info, #update
        TO search info, #retrive
        To delete, #delete
        to exit, #exit""")
        command = input("Enter the command:")
        if command == '#add':
           students = op.add(key,students)
           print("Added!")
        elif command == '#retrive':
            id = col.id_get()
            op.search(id,students)
        elif command == "#update":
            id = col.id_get()
            students = op.update(id,students)
        elif command == '#delete':
            id = col.id_get()
            students = op.delete(id,students)
        elif command == '#students':
            op.print_(students)
        elif command == '#exit':
            op.file_closer(students)
            print("Bye!")
            break
        else:
            print("Invalid command")
            continue
main()
    

        