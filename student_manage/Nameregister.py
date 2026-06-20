def name_register():
    register_no = input("Enter your register number: ")
    name = input("Enter your student name: ")
    age = input("Enter students age: ")
    dob = input("Enter students date of birth: ")
    email = input("Enter students email: ")
    password = input("Enter students password: ")
    details = [register_no,name,age,dob,email,password] 
    return details