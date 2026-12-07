# Represents a student and their grades.
class Student:
    def __init__(self, name):
        self._name = name
        self._grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self._grades.append(grade)
        else:
            print("Grade must be between 0 and 100.")

    def get_name(self):
        return self._name

    def get_average(self):
        if len(self._grades) == 0:
            return 0

        return sum(self._grades) / len(self._grades)

    def show_info(self):
        print(f"Student: {self._name}")
        print(f"Grades: {self._grades}")

        if len(self._grades) == 0:
            print("Average: No grades yet")
        else:
            print(f"Average: {self.get_average():.1f}")


# Stores students and handles searching.
class Classroom:
    def __init__(self):
        self._students = []

    def add_student(self, student)
        self._students.append(student)

    def find_student(self, name):
        for student in self._students:
            # Ignore capital letters and extra spaces when searching.
            if student.get_name().lower() == name.strip().lower():
                return student

        return None


# Create students with sample grades.
daniel = Student("Daniel")
daniel.add_grade(75)
daniel.add_grade(85)

melisa = Student("Melisa")
melisa.add_grade(85)
melisa.add_grade(95)

# Store the students in a classroom.
classroom = Classroom()
classroom.add_student(daniel)
classroom.add_student(melisa)

# Keep searching until the user types "exit".
while True:
    name = input("\nEnter a student's name, or 'exit' to quit: ")

    if name.strip().lower() == "exit":
        break

    student = classroom.find_student(name)

    if student is None:
        print("Student not found.")
    else:
        student.show_info()