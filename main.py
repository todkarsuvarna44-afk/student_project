from student import Add_student
obj=Add_student()

while True:
    print("\n1.Add student")
    print("2.Show students")
    print("3.Exit")
    

    choice=input("Enter choice:")

    if choice == "1":
        obj.add_student()
    elif choice == "2":
        obj.show_students()
    elif choice =="3":
        print("Exiting...")
        break
    else:
        print("Invalid choice ! Try again.")