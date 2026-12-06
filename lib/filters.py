def filter_students_by_major(students, major):
    """Return a list of student tuples matching the specified major."""
    return [student for student in students if student[2] == major]