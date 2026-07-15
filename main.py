class college:

    def college_info(self):
        print("\n============  COLLEGE INFORMATION  ==========")
        print("College name       : Maharishi kashyap government polytechnic college")
        print("Branch             : Computer Engineering")
        print("State              : Haryana")
        print("Facilities         : Library, Computer lab, Sports, Wifi")
        print("================================================")

    def student_info(self):
        print("\n==========   STUSENT INFORMATION  ==========")
        print("Name               : Ankit Parjapat")
        print("Roll Number        : 251640800004")
        print("Branch             : Computer Engineering")
        print("year               : 1st Year")
        print("=================================================")

    def course_info(self):
        print("\n==========  COURSE INFORMATION  ==========")
        print("1.  Python")
        print("2.  C Programming")
        print("3.  Mathematics")
        print("4.  Physics")
        print("5.  Engineering Graphics")
        print("==================================================")

    def faculty_info(self):
        print("\n==========  FACULTY INFORMATION  ==========")
        print("Class Incharge  :  Ravinder Kumar")
        print("Physics Teacher :  Dr. Sumit")
        print("Math Teacher    :  Dr. Niranjan Nehra")
        print("===================================================")

    def developer_info(self):
        print("\n==========  DEVELOPER INFORMATION  ==========")
        print("Developer       :  Ankit Parjapat")
        print("Project         :  College Information Management System")
        print("Language        :  Python")
        print("Version         :  1.0")

college = college()

while True:

    print("\n========================================================")
    print("             COLLEGE INFORMATION SYSTEM")
    print("===========================================================")
    print("1. College Information")
    print("2. Student Information")
    print("3. Course Information")
    print("4. Faculty Information")
    print("5. About Developoer")
    print("6. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        college.college_info()

    elif choice == 2:
        college.student_info()

    elif choice == 3:
        college.course_info()

    elif choice == 4:
        college.faculty_info()

    elif choice == 5:
        college.developer_info()

    elif choice == 6:
        print("\nThank You! Visit Again...")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")