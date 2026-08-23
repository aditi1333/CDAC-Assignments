class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Total Marks:", self.marks)


name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")
marks = input("Enter Total Marks: ")

student = Student(name, roll_no, marks)

print("\nStudent Details:")
student.display()