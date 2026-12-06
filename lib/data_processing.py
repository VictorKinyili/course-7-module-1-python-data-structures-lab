def format_student_data(student):
    """Return a formatted string containing a student's ID, Name, and Major."""
    student_id, name, major = student
    return f"ID: {student_id} | Name: {name} | Major: {major}"


def display_students(students):
    """Loop through all students and print each formatted record."""
    for student in students:
        print(format_student_data(student))