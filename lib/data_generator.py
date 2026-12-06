def student_generator(students, major):
    """Return a generator expression yielding students with the specified major."""
    return (student for student in students if student[2] == major)