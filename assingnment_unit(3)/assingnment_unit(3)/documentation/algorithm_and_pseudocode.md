# Algorithm and Pseudocode

## 1. Add Student
Algorithm:
1. Get roll number and name.
2. Check that the roll number is not already present.
3. Get marks for three subjects and attendance.
4. Check that all values are within 0 to 100.
5. Add the record to the student list.
6. Save the list in the data file.

Pseudocode:
```
START
INPUT roll number
IF roll number already exists
    DISPLAY duplicate message
ELSE
    INPUT name, three marks, attendance
    IF values are valid
        ADD student record
        SAVE records
    ELSE
        DISPLAY error
    ENDIF
ENDIF
STOP
```

## 2. Search Student
1. Ask for roll number.
2. Search the student list.
3. Display the record if found; otherwise display not found.

## 3. Update Student
1. Ask for roll number.
2. Find the student.
3. If found, accept new name, marks, and attendance.
4. Validate the values and save the updated record.

## 4. Delete Student
1. Ask for roll number.
2. Find the student.
3. If found, remove it and save the list.
4. Otherwise display not found.

## 5. Calculate Average and Grade
Average = Sum of marks / Number of subjects.
Use the grade criteria written in README.md.

## 6. Generate Report
1. Check whether records exist.
2. Sort records by roll number.
3. Calculate average and grade for each student.
4. Write the details into `reports/student_report.txt`.

## 7. Save and Load
- Load records from `data/students.json` when the program starts.
- Save records to the same file after changes.
