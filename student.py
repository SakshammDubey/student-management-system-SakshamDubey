class Student:
    def __init__(self, roll_number, name, marks):

        self.roll_number = roll_number
        self.name = name
        self.marks = marks

    def get_grade(self):
        if self.marks >= 90 and self.marks <= 100: 
            return "A+"
        elif self.marks >= 80 and self.marks < 90: 
            return "A"
        elif self.marks >= 70 and self.marks < 80: 
            return "B"
        elif self.marks >= 60 and self.marks < 70: 
            return "C"
        elif self.marks >= 40 and self.marks < 60: 
            return "D"
        else: 
            return "Fail"
    
    def display_students(self):
        print("---------------------------------")
        print(f"Roll No : {self.roll_number}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {self.get_grade()}")
        print("---------------------------------")

class Manage_Student:
    def __init__(self):
        self.students = []

    def add_student(self, roll_number, name, marks):
        for student in self.students:
            if student.roll_number == roll_number:
                return False
        self.students.append(Student(roll_number, name, marks))
        return True

    def search_student(self, roll_number):
        for student in self.students:
            if student.roll_number == roll_number:
                return student
        return None
    
    def update_marks(self, roll_number, new_marks):
        student = self.search_student(roll_number)
        if student and 0 <= new_marks <= 100:
            student.marks = new_marks
            return True
        return False
    
    def delete_student(self, roll_number):
        student = self.search_student(roll_number)
        if student:
            self.students.remove(student)
            return True
        return False
    
    def display_topper(self, marks):
        topper_student = max(self.students, key=lambda x: x.marks)
        return topper_student

    
        
    
