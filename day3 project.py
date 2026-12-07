
class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):

        if self.marks < 0 or self.marks > 100:
            return "Invalid marks"

        elif self.marks >= 90:
            return "A"

        elif self.marks >= 75:
            return "B"

        elif self.marks >= 50:
            return "C"

        else:
            return "Needs improvement"


# Get number of students as a input
n = int(input("Enter number of students: "))

students = []

# enter student deatils
for i in range(n):
    print("\nEnter student", i + 1, "details")

    name = input("Enter name: ")
    marks = int(input("Enter marks: "))

    s = Student(name, marks)
    students.append(s)


# Display all student results
print("\n--- Student Results ---")

for student in students:
    print("Name:", student.name)
    print("Marks:", student.marks)
    print("Grade:", student.calculate_grade())
    print("-------------------")
