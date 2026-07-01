import operations as op
import student_detailer_collecter as col
def main():
    key = ["ID_no","First_Name","Last_name","Date_of_Birth","Email_id","ph_no"]
    df = op.crud(r"students_detail.json",key=key)
    
    while True:
        print("""\tTo Add student,#add
        To view students ,#students
        TO update info, #update
        TO search info, #retrive
        To delete, #delete
        to exit, #exit""")
        command = input("Enter the command:")
        choice = {"#add":df.add,"#students":df.print_}
        choice_withid = {"#retrive":df.search,"#update":df.update,'#delete':df.delete}
        x = choice.keys()
        if command in choice.keys():
            choice[command]()
        elif command in choice_withid.keys():
            id = col.id_get()
            choice_withid[command](id = id)
        elif command == '#exit':
            df.file_closer()
            print("Bye!")
            break
        else:
            print("Invalid command")
            continue
main()
    
    