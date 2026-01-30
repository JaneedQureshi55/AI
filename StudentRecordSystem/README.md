# Student Record System - GUI Application

A comprehensive desktop application for managing student records with a user-friendly graphical interface.

## Features

- **Add Students**: Create new student records with detailed information
- **View Students**: Browse all student records in a sortable table
- **Search**: Search students by Roll Number, Name, or Email
- **Edit Records**: Update existing student information
- **Delete Records**: Remove student records from the system
- **View Details**: Display complete student information
- **Data Persistence**: SQLite database for reliable data storage

## System Requirements

- Python 3.7 or higher
- tkinter (usually comes with Python)
- sqlite3 (usually comes with Python)

## Installation

1. Navigate to the StudentRecordSystem directory
2. No additional packages required (uses built-in Python modules)

## How to Run

Run the following command from the StudentRecordSystem directory:

```bash
python main.py
```

## Usage Guide

### Adding a Student
1. Fill in all the required fields in the left panel:
   - Roll No (unique identifier)
   - Name
   - Email
   - Phone
   - Address
   - Date of Birth (YYYY-MM-DD format)
   - Grade
   - GPA
   - Enrollment Date (YYYY-MM-DD format)

2. Click the "Add Student" button

### Viewing Students
- All students are displayed in the table on the right
- Click on any student row to load their details into the form

### Searching Students
- Use the Search field to filter students by:
  - Roll Number
  - Name
  - Email
- The table updates in real-time as you type

### Editing a Student
1. Click on a student row to load their details
2. Modify the required fields
3. Click "Update Student" button

### Deleting a Student
1. Select a student from the table
2. Click "Delete Selected" button
3. Confirm the deletion when prompted

### Viewing Full Details
1. Select a student from the table
2. Click "View Details" button to see complete information

## Database Schema

The application uses SQLite with the following table structure:

```
students:
- id (Primary Key)
- roll_no (Unique)
- name
- email
- phone
- address
- date_of_birth
- grade
- gpa
- enrollment_date
```

## File Structure

```
StudentRecordSystem/
├── main.py              # Main GUI application
├── database.py          # Database management module
├── student_records.db   # SQLite database (created on first run)
└── README.md           # Documentation
```

## Features Explanation

### Database Module (database.py)
- Handles all database operations
- Manages SQLite connection and queries
- Provides methods for CRUD operations

### GUI Application (main.py)
- Built with tkinter
- Responsive and user-friendly interface
- Real-time search functionality
- Form validation

## Tips

- Date fields should be in YYYY-MM-DD format (e.g., 2005-03-15)
- GPA should be a decimal number (e.g., 3.75)
- Roll Number must be unique for each student
- Use the Search field to quickly find students
- Click "Refresh" to reload all student records

## Troubleshooting

### Issue: "No module named tkinter"
- **Solution**: tkinter is usually included with Python, but if missing:
  - On Ubuntu/Debian: `sudo apt-get install python3-tk`
  - On Fedora: `sudo dnf install python3-tkinter`
  - On macOS: Use Homebrew or Python.org version

### Issue: Database file getting large
- **Solution**: The database file grows with data - this is normal. Consider archiving old records periodically.

## Future Enhancements

- Export records to CSV/Excel
- Generate student reports
- Attendance tracking
- Grade calculation
- Email notifications
- Backup and restore functionality
- User authentication
- Multiple class/batch management

---

**Version**: 1.0
**Created**: 2026
**License**: Open Source
