class Add_student:

    def add_student(self):
        while True:
            name = input("Enter name (or type 'stop' to finish): ")
            if name.lower() == "stop":
                break

            roll = input("Enter roll no: ")
            marks = input("Enter marks: ")

            try:
                with open("data.txt", "r") as f:
                    first = f.read(1)
            except FileNotFoundError:
                first = ""

            with open("data.txt", "a") as f:
                if first == "":
                    f.write(f"{'Name':15} {'Roll No':10} {'Marks':10}\n")
                    f.write("-" * 37 + "\n")

                f.write(f"{name:15} {roll:10} {marks:10}\n")

            print("Student added successfully!\n")

        print("All students added successfully!")


    def show_student(self):
        print("\n--- Student List ---")
        try:
            with open("data.txt", "r") as f:
                data = f.readlines()
                if not data:
                    print("No student data available")
                else:
                    for line in data:
                        print(line, end="")
        except FileNotFoundError:
            print("No data file found. Please add student first.")


    # 🔹 Update Student
    def update_student(self):
        roll_search = input("Enter roll number to update: ")

        found = False
        new_data = []

        try:
            with open("data.txt", "r") as f:
                lines = f.readlines()

            # Header ठेव
            new_data.append(lines[0])
            new_data.append(lines[1])

            for line in lines[2:]:
                name = line[0:15].strip()
                roll = line[15:25].strip()
                marks = line[25:35].strip()

                if roll == roll_search:
                    print("Student found. Enter new details:")
                    new_name = input("New Name: ")
                    new_marks = input("New Marks: ")

                    new_data.append(f"{new_name:15} {roll:10} {new_marks:10}\n")
                    found = True
                else:
                    new_data.append(line)

            if found:
                with open("data.txt", "w") as f:
                    f.writelines(new_data)
                print("Student updated successfully ✅")
            else:
                print("Student not found ❌")

        except FileNotFoundError:
            print("No data file found.")


    # 🔹 Delete Student (Specific)
    def delete_student(self):
        roll_search = input("Enter roll number to delete: ")

        found = False
        new_data = []

        try:
            with open("data.txt", "r") as f:
                lines = f.readlines()

            # Header ठेव
            new_data.append(lines[0])
            new_data.append(lines[1])

            for line in lines[2:]:
                name = line[0:15].strip()
                roll = line[15:25].strip()
                marks = line[25:35].strip()

                if roll == roll_search:
                    print(f"Deleted: {name}, Roll: {roll}, Marks: {marks}")
                    found = True
                    continue
                else:
                    new_data.append(line)

            if found:
                with open("data.txt", "w") as f:
                    f.writelines(new_data)
                print("Student deleted successfully 🗑️")
            else:
                print("Student not found ❌")

        except FileNotFoundError:
            print("No data file found.")


# ==============================
# Main menu
# ==============================
if __name__ == "__main__":
    obj = Add_student()

    while True:
        print("\n1. Add student")
        print("2. Show students")
        print("3. Update student")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            obj.add_student()
        elif choice == "2":
            obj.show_student()
        elif choice == "3":
            obj.update_student()
        elif choice == "4":
            obj.delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.")
