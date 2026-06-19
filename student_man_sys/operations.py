import student_detailer_collecter as col
import converter
import json
class crud:
    def __init__(self,filename,key):
        self.file = filename
        self.key = key
        students_ = []
        try:
            with open(self.file,'r') as file:
                data = json.load(file)
                for i in data:
                    students_.append(i)
                self.students = students_
                return None
        except FileNotFoundError:
            self.students = students_
    def file_closer(self):
        try:
            jsonformat = json.dumps(self.students,indent=6)
            with open (self.file,'w') as file:
                file.write(jsonformat)
            return "completed"
        except (FileNotFoundError,FileExistsError):
            return "error"
    def add(self):
        details = col.new_detail_collecter()
        student = converter.dict_converter(self.key,details)
        self.students.append(student)
        return self
    def search(self,id):
        for student in self.students:
            if student["ID_no"] == id:
                print(student)
                return
        print("no student found!")
    def update(self,id):
        for student in self.students:
            if student["ID_no"] == id:
                print(student)
                col_to_update = col.get_detail_to_update()
                choice_map = {"First_Name":col.f_name,
                "Last_name":col.l_name,
                "Date_of_Birth":col.dob_,
                "Email_id":col.email_,
                "ph_no":col.ph_}
                for x in col_to_update:
                    student[x] = choice_map[x]()
                print("Updated!")
                break
    def delete(self,id):
        for student in self.students:
            if student["ID_no"] == id:
                print(student)
                name = student["First_Name"]
                print(f"confirm to delete student {name} {id}")
                while True:
                    con = input("Confirm to delete ? (yes/no) : ")
                    if con == 'yes':
                        self.students.pop(self.students.index(student))
                        break
                    elif con == 'no':
                        return students
                    else:
                        print("Invalid")
                print("Deleted!")        
                break
        return students
    def print_(self):
        print(self.students)