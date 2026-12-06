# Student Data Management System

A Python application for storing, filtering, formatting, and processing student records using core Python data structures, comprehensions, set operations, and generator expressions.

## Features

- **Structured Student Records (`student_data.py`):** Stores student information as immutable `(ID, Name, Major)` tuples inside a list.
- **Dynamic Filtering (`filter.py`):** Uses list comprehensions to filter student records by major.
- **Formatted Output (`data_processing.py`):** Formats individual student tuples into readable strings and displays full student rosters.
- **Unique Attribute Tracking (`set_operations.py`):** Uses set comprehensions to efficiently identify all unique majors without duplicates.
- **Memory-Efficient Processing (`data_generator.py`):** Uses generator expressions for lazy evaluation when streaming large student datasets by major.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <your-forked-repo-url>
   cd <repo-folder-name>
   ```

2. **Install dependencies and activate the virtual environment:**
   ```bash
   pipenv install
   pipenv shell
   ```

3. **Run the test suite to verify setup:**
   ```bash
   pytest
   ```

## Usage Examples

```python
from student_data import students
from filter import filter_students_by_major
from data_processing import format_student_data, display_students
from set_operations import unique_majors
from data_generator import student_generator

# Display all student records
display_students(students)

# Filter students by major using a list comprehension
cs_students = filter_students_by_major(students, "Computer Science")
print(cs_students)

# Get all unique majors using a set comprehension
majors = unique_majors(students)
print(majors)

# Lazily iterate over students by major using a generator expression
math_gen = student_generator(students, "Mathematics")
print(next(math_gen))
```

## Project Structure

```text
├── student_data.py      # Sample dataset of student tuples
├── filter.py            # List comprehension filtering functions
├── data_processing.py   # Student string formatting and display functions
├── set_operations.py    # Set comprehension functions for unique attributes
├── data_generator.py    # Generator expressions for lazy dataset processing
└── README.md            # Project documentation
```