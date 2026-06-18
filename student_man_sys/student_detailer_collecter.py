def new_detail_collecter():
    student_id = id_col()
    student_first_name = f_name()
    student_Last_name = l_name()
    dob  = dob_()
    email = email_()
    ph = ph_()
    return [student_id,student_first_name, student_Last_name,dob,email,ph]
def id_col():
    while True:
        try:
            student_id = int(input("id:"))
            break
        except ValueError:
            print("Invalid entry (.,\!@#$%^&) are not allowed,\nEnter the correct detail")
    return student_id
def f_name():
    while True:
        student_first_name = str(input("First Name:"))
        if student_first_name.isalpha() == False:
            print("Invalid Name,\n Name does not contain(123!@)")
            continue
        break
    return student_first_name
    pass
def l_name():
    while True:
        student_Last_name = input("Last Name:")
        if student_Last_name.isalpha() == False:
            print("Invalid Name,\n Name does not contain(123!@<space>)")
            continue
        break
    return student_Last_name
def dob_():
    while True:
        print("Format\"DD/MM/YYYY\"")
        dob = input("Enter date of birth:")
        try:
            if len(dob) != 10:
                print("invalid date")
                continue
            elif dob[2] != "/" or dob[5] != "/":
                print("invalid date format")
                continue
            elif int(dob[0:2]) > 31 or int(dob[0:2]) <= 0:
                print("invalid date")
                continue
            elif int(dob[3:5]) >12 or int(dob[3:5]) <= 0:
                print("invalid month")
                continue
            elif int(dob[6:]) > 9999 or int(dob[6:]) <= 0:
                print("invalid year")
                continue
            break
        except (ValueError,TypeError):
            print("invalid date")
            continue
    return dob
def email_():
    while True:
        email = input("Enter the Email:")
        if "@" not in email or ".com" not in email:
            print("Invalid Email")
            continue
        break
    return email
def ph_():
    while True:
        try:
            ph = int(input("Enter phone number:"))
            if len(str(ph)) != 10:
                raise ValueError
        except (ValueError,TypeError):
            print("invalid ph no")
            continue
        break
    return ph
def id_get():
    while True:
        try:
            id = int(input("Enter the id:"))
            break
        except ValueError:
            print("Invalid id")
            continue
    return id
def get_detail_to_update():
    col = ["First_Name","Last_name","Date_of_Birth","Email_id","ph_no"]
    col_to_update = []
    index = 0
    for x in col:
        index += 1
        print(f"To update {x} enter : {index}")
    while True:
        try:
            wish = input("Enter the no:")
            break
        except ValueError:
            print("Invalid no")
            continue
    for x in wish:
        x = int(x)
        col_to_update.append(col[x - 1])
    return col_to_update