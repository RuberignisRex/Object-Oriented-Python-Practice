# Create a class called Student with the following attributes: name (string), email (string), grades (list of integers)

class student:
    def __init__(self, name, email, grades):
        self.name = name
        self.email = email
        self.grades = list(grades)
        
# Add the following methods: 
    # add_grade(self, grade): Adds a grade to the grades list.
    # average_grade(self): Returns the average of all grades.
    # display_info(self): Prints the student’s name, email, and grades.
        
    def add_grade(self, grade):
            self.grades.append(grade)
    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    def display_info(self):
        return(f"Name: {self.name}, Email: {self.email}, Grades: {self.grades}")
# Add a method to the Student class called grades_tuple(self) that returns the grades as a tuple.
    def grades_tuple(self):
        return tuple(self.grades)


# Create 3 student objects with different names, emails, and initial grades.
students = [
    student("Alice", "alice@email.com", [85, 90, 78]),
    student("Bob", "bob@email.com", [88, 92, 80]),
    student("Charlie", "charlie@emailcom", [90, 85, 87]),
]

# Add 2 new grades to each student using the add_grade method.
students[0].add_grade(95)
students[0].add_grade(88)
students[1].add_grade(91)
students[1].add_grade(84)
students[2].add_grade(89)
students[2].add_grade(93)

# Print the information and average grade for each student using display_info.
student1_info = students[0].display_info() + f", Average Grade: {students[0].average_grade()}"
student2_info = students[1].display_info() + f", Average Grade: {students[1].average_grade()}"
student3_info = students[2].display_info() + f", Average Grade: {students[2].average_grade()}"

print(student1_info)
print(student2_info)
print(student3_info)

# Create a dictionary called student_dict that maps each student’s email to their corresponding Student object.
student_dict = {}
for student in students:
    student_dict[student.email] = student
    
# Write a function get_student_by_email(email) that retrieves a student object from the dictionary safely using .get().
def get_by_email(email):
    return student_dict.get(email)

# Create a set of all unique grades across all students and print it.
unique_grades = set()
for student in students:
    for grade in student.grades:
        unique_grades.add(grade)
        
print("Unique Grades:", unique_grades)

# Demonstrate that tuples are immutable by trying to change a value (catch the exception with try/except and print a message).
grades_tuple = students[0].grades_tuple()
print("Grades Tuple:", grades_tuple)
try:
    grades_tuple[0] = 100
except TypeError as e:
    print("Error: Tuples cannot be modified.")
    
# Remove the last grade from each student’s grades list using .pop().
for student in students:
    if student.grades:
        student.grades.pop()

# Access and print the first and last grade for each student.
for student in students:
    if student.grades:
        first_grade = student.grades[0]
        last_grade = student.grades[-1]
        print(f"{student.name}'s first grade: {first_grade}, last grade: {last_grade}")
    else:
        print(f"{student.name} has no grades.")
        
# Print the number of grades each student has using len().
for student in students:
    print(f"{student.name} has {len(student.grades)} grades.")
    
# Use regular expressions to validate that each student’s email follows the format: name@domain.com.
import re
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
for student in students:
    if re.match(email_pattern, student.email):
        print(f"{student.email} is a valid email.")
    else:
        print(f"{student.email} is not a valid email.")
        
# Count how many grades are above 90 across all students.
above_90 = 0
for student in students:
    for grade in student.grades:
        if grade > 90:
            above_90 += 1
print("Number of grades above 90:", above_90)