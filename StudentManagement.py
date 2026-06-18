class Student:
    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("\nStudent ID :", self.student_id)
        print("Name       :", self.name)
        print("Age        :", self.age)
        print("Marks      :", self.marks)


class StudentManagementSystem:

    def __init__(self):
        self.student = []      # empty list

    # Add student details
    def add_student(self):
        student_id = int(input("Enter Student ID : "))
        name = input("Enter Student Name : ")
        age = int(input("Enter Student Age : "))
        marks = float(input("Enter Student Marks : "))

        student = Student(student_id, name, age, marks)
        self.student.append(student)

        print("Student Added Successfully!")

    # View all students
    def view_student(self):
        if len(self.student) == 0:
            print("No Students Found!")
        else:
            for i in self.student:
                i.display()

    # Search student
    def search_student(self):
        student_id = int(input("Enter Student ID to Search : "))

        for i in self.student:
            if i.student_id == student_id:
                print("Student Found!")
                i.display()
                return

        print("Student Not Found!")

    # Update marks
    def update_marks(self):
        student_id = int(input("Enter Student ID : "))

        for i in self.student:
            if i.student_id == student_id:
                new_marks = float(input("Enter New Marks : "))
                i.marks = new_marks
                print("Marks Updated Successfully!")
                return

        print("Student Not Found!")

    # Delete student
    def delete_student(self):
        student_id = int(input("Enter Student ID : "))

        for i in self.student:
            if i.student_id == student_id:
                self.student.remove(i)
                print("Student Deleted Successfully!")
                return

        print("Student Not Found!")

    # Display topper
    def display_topper(self):
        if len(self.student) == 0:
            print("No Student Available!")
        else:
            topper = self.student[0]

            for i in self.student:
                if i.marks > topper.marks:
                    topper = i

            print("\nTopper Details:")
            topper.display()


sms = StudentManagementSystem()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Display Topper Student")
    print("7. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        sms.add_student()

    elif choice == 2:
        sms.view_student()

    elif choice == 3:
        sms.search_student()

    elif choice == 4:
        sms.update_marks()

    elif choice == 5:
        sms.delete_student()

    elif choice == 6:
        sms.display_topper()

    elif choice == 7:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")

