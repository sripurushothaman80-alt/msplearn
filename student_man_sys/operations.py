import student_detailer_collecter as col
import converter
import json
def file_opener():
    students = []
    try:
        with open("students_detail.json",'r') as file:
            data = json.load(file)
            for i in data:
                students.append(i)
            return students
    except FileNotFoundError:
        return students
def file_closer(students):
    try:
        jsonformat = json.dumps(students,indent=6)
        with open ("students_detail.json",'w') as file:
            file.write(jsonformat)
        return "completed"
    except (FileNotFoundError,FileExistsError):
        return "error"
def add(key,lists):
    details = col.new_detail_collecter()
    student = converter.dict_converter(key,details)
    lists.append(student)
    return lists
def search(id,students):
    for student in students:
        if student["ID_no"] == id:
            print(student)
            return
    print("no student found!")
def update(id,students):
    for student in students:
        if student["ID_no"] == id:
            print(student)
            col_to_update = col.get_detail_to_update()
            for x in col_to_update:
                if x == "First_Name":
                    student[x] = col.f_name()
                    pass
                elif x == "Last_name":
                    student[x] = col.l_name()
                    pass
                elif x == "Date_of_Birth":
                    student[x] = col.dob_()
                    pass
                elif x == "Email_id":
                    student[x] = col.email_()
                    pass
                elif x == "ph_no":
                    student[x] = col.ph_()
                    pass
            print("Updated!")
            break
    return students
def delete(id,students):
    for student in students:
        if student["ID_no"] == id:
            print(student)
            name = student["First_Name"]
            print(f"confirm to delete student {name} {id}")
            while True:
                con = input("yes or no")
                if con == 'yes':
                    students.pop(students.index(student))
                    break
                elif con == 'no':
                    return students
                else:
                    print("Invalid")
            break
    return students
def print_(students):
    print(students)
