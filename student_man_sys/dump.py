def detail_collector():# messy function
    while True:
        try:
            student_id = int(input("id:"))
            break
        except ValueError:
            print("Invalid entry (.,\!@#$%^&) are not allowed,\nEnter the correct detail")

    while True:
        student_first_name = str(input("First Name:"))
        if student_first_name.isalpha() == False:
            print("Invalid Name,\n Name does not contain(123!@)")
            continue
        break
    while True:
        student_Last_name = input("Last Name:")
        if student_Last_name.isalpha() == False:
            print("Invalid Name,\n Name does not contain(123!@<space>)")
            continue
        break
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
    while True:
        email = input("Enter the Email:")
        if "@" not in email or ".com" not in email:
            print("Invalid Email")
            continue
        break
    while True:
        try:
            ph = int(input("Enter phone number:"))
            if len(str(ph)) != 10:
                raise ValueError
        except (ValueError,TypeError):
            print("invalid ph no")
            continue
        break
    return [student_id,student_first_name, student_Last_name,dob,email,ph]
