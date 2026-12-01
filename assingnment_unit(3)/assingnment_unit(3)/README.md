# Student Record and Academic Management System

A beginner-friendly Python project for managing student details, marks, attendance, and academic reports.

## Requirements
- Python 3
- No extra libraries are required

## How to run
1. Extract the ZIP file.
2. Open the `Student_Record_Management_System` folder in VS Code or IDLE.
3. Open a terminal in the project folder.
4. Run:

   `python src/main.py`

   If your computer uses the `python3` command, run `python3 src/main.py`.

## Features
- Add, search, update, and delete student records
- Calculate average marks and grades
- Store records permanently in `data/students.json`
- Generate a text report in `reports/student_report.txt`
- Handle invalid marks, missing records, missing data files, and invalid menu choices

## Grade criteria
- 90 to 100: A
- 75 to below 90: B
- 60 to below 75: C
- 40 to below 60: D
- Below 40: F

## Project structure
- `src/main.py` - Main Python program and functions
- `data/students.json` - Saved student records
- `reports/` - Generated student report
- `documentation/` - Algorithms, pseudocode, and test cases
- `screenshots/` - Place your program screenshots here

## Note
The program asks for three subject marks and attendance percentage for each student. Run it from the main project folder so the data and report folders are found correctly.
