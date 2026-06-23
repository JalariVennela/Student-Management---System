from student import Student

students=[]

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1.Add Student")
    print("2.View All Students")
    print("3.Search Student")
    print("4.Update Marks")
    print("5.Delete Student")
    print("6.Calculate Result")
    print("7.Display Topper")
    print("8.Display Failed Students")
    print("9.Total Student Count")
    print("10.Exit")

    choice=int(input("Enter Choice : "))


    if choice==1:

        sid=int(input("Student ID : "))
        name=input("Name : ")
        age=int(input("Age : "))
        course=input("Course : ")

        marks=[]

        for i in range(3):

            m=int(input(f"Subject {i+1} Marks : "))
            marks.append(m)

        s=Student(sid,name,age,course,marks)

        students.append(s)

        print("Student Added Successfully")


    elif choice==2:

        for s in students:
            s.display()


    elif choice==3:

        sid=int(input("Enter ID : "))

        found=False

        for s in students:

            if s.sid==sid:

                s.display()

                found=True

        if not found:
            print("Student Not Found")


    elif choice==4:

        sid=int(input("Enter ID : "))

        for s in students:

            if s.sid==sid:

                s.marks=[]

                for i in range(3):

                    m=int(input(f"New Subject {i+1} Marks : "))

                    s.marks.append(m)

                print("Marks Updated")


    elif choice==5:

        sid=int(input("Enter ID : "))

        for s in students:

            if s.sid==sid:

                students.remove(s)

                print("Student Deleted")

                break


    elif choice==6:

        sid=int(input("Enter ID : "))

        for s in students:

            if s.sid==sid:

                print("Name :",s.name)

                print("Total :",s.total())

                print("Average :",round(s.average(),2))

                print("Grade :",s.grade())


    elif choice==7:

        topper=max(students,key=lambda x:x.average())

        print("\nClass Topper")

        topper.display()


    elif choice==8:

        print("\nFailed Students")

        for s in students:

            if s.average()<60:

                print(s.name)


    elif choice==9:

        print("Total Students :",len(students))


    elif choice==10:

        print("Thank You")

        break


    else:

        print("Invalid Choice")