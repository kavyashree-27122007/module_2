# Student Record Management System

A lightweight Python CLI application for managing student records with automatic CSV persistence and JSON export support.

## Features

- **Add Student**: Create new student records with auto-incremented IDs (`id`, `name`, `age`, `course`, `marks`) and input validation for numeric fields.
- **View Students**: Display all stored student records in a formatted table.
- **Update Student**: Modify an existing student's name, course, and marks by ID.
- **Delete Student**: Remove a student record by ID.
- **Search Students**: Case-insensitive keyword search across student names and courses.
- **Top 3 by Marks**: Rank and display the top 3 students based on marks.
- **Export to JSON**: Export all current records to `students.json`.
- **Automatic Persistence**: Loads records from `students.csv` on startup and saves changes after every menu action.

## Requirements

- Python 3.x (uses only Python standard library modules: `csv`, `json`, `os`)

## Project Structure

```text
module_2/
├── student_management.py   # Main CLI application
├── README.md               # Project documentation
└── .gitignore              # Ignored Python cache files
```

## Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/kavyashree-27122007/module_2.git
   cd module_2
   ```

2. Run the application:

   ```bash
   python student_management.py
   ```

## Menu Options

```text
1. Add  2. View  3. Update  4. Delete
5. Search  6. Top 3 by marks  7. Export to JSON  0. Exit
```

## Data Files

- `students.csv`: Automatically created and updated in the working directory with columns `id,name,age,course,marks`.
- `students.json`: Generated when selecting option `7` (Export to JSON).
