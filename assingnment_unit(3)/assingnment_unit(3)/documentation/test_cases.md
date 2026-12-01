# Testing Report

| Test | Input / Action | Expected result |
|---|---|---|
| Add valid student | Unique roll number, name, marks 0-100, attendance 0-100 | Student is saved |
| Duplicate roll number | Enter an existing roll number | Duplicate message appears |
| Invalid marks | Enter -5 or 110 | Error message appears; record is not added |
| Text instead of marks | Enter `abc` for marks | Program handles ValueError |
| Search existing student | Enter a saved roll number | Student details appear |
| Search missing student | Enter an unknown roll number | Not found message appears |
| Update student | Enter an existing roll number and valid new details | Record is updated |
| Delete student | Enter an existing roll number | Record is deleted |
| Invalid menu choice | Enter 9 | Invalid choice message appears |
| Persistence | Exit and run the program again | Previously saved records load |
| Generate report | Choose report option when records exist | Text report is created |

## Testing types
- Unit testing: check average and grade functions.
- Module testing: check add, search, update, and delete separately.
- File testing: check that records save and load.
- Exception testing: enter text instead of numbers and test missing files.
- Boundary testing: test marks and attendance at 0 and 100.
- Integration testing: use the complete menu from adding a student to generating a report.
