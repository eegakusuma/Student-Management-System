# Student Management system
students = []
class Student:
    def __init__(self, first_name, last_name, roll_no):
        self.first_name = first_name
        self.last_name = last_name
        self.roll_no = roll_no

def add_student():
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    roll_no = input("Enter your roll no:")
    s = Student(first_name, last_name, roll_no)
    students.append(s)

def View_students():
    if students:
        for s in students:
            print(s.first_name, s.last_name, s.roll_no)
    else:
        print("No Students Found")


while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        View_students()
    elif choice == "3":
        print("Exiting Program...")
        break
    else:
        print("Invalid Choice! Try Again.\n")