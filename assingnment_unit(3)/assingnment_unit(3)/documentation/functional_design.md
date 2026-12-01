# Functional Design Document

## Project title
Student Record and Academic Management System

## Objective
To create a simple Python application that stores student details permanently, manages academic records, calculates averages and grades, and generates reports.

## Input
- Roll number
- Student name
- Marks in three subjects
- Attendance percentage
- Menu choice

## Processing
- Search records using roll number.
- Calculate average using `sum()` and `len()`.
- Assign a grade based on the average.
- Save and load records using JSON file handling.

## Output
- Student details
- Average marks and grade
- Confirmation or error messages
- Student report text file

## Main functions
`add_student()`, `search_student()`, `update_student()`, `delete_student()`, `calculate_average()`, `calculate_grade()`, `generate_report()`, `save_data()`, and `load_data()`.

## Exception handling
The program handles missing files, damaged JSON data, and invalid numeric input. It also checks invalid marks, attendance, roll numbers, and menu choices.
