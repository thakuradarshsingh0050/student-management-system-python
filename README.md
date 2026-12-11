# Student Management System (Python + SQLite)

A beginner-friendly, menu-driven console project for managing student records. It is suitable for a BCA semester project and uses only Python's built-in `sqlite3` module, so no extra packages are needed.

## Features

- Add a student (roll numbers must be unique)
- View all saved students
- Search by student name or roll number
- Update a student's name, course, semester, or email
- Delete a student after confirmation
- Store records persistently in a local SQLite database

## Requirements

- Python 3.8 or newer
- No third-party libraries

## Run the project

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py` instead.

The `students.db` file is created automatically beside `main.py` when the program first runs. It contains the student data and should not be shared if it contains real personal information.

## Project structure

```text
student-management-system-python/
├── main.py        # Menu and database operations
├── README.md      # Project information and run instructions
└── .gitignore     # Excludes generated database/cache files
```

## Database table

The `students` table stores: `id`, `name`, `roll_no`, `course`, `semester`, and `email`. The `id` is generated automatically, and `roll_no` is unique.

## Concepts demonstrated

Python functions, loops, dictionaries, input validation, SQLite CRUD operations, parameterized SQL queries, and exception handling.
