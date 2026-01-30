import sqlite3
import os

class StudentDatabase:
    def __init__(self, db_name='student_records.db'):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        """Initialize the database and create tables if they don't exist"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                email TEXT,
                phone TEXT,
                address TEXT,
                date_of_birth TEXT,
                grade TEXT,
                gpa REAL,
                enrollment_date TEXT
            )
        ''')
        
        conn.commit()
        conn.close()

    def add_student(self, roll_no, name, email, phone, address, dob, grade, gpa, enrollment_date):
        """Add a new student to the database"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO students (roll_no, name, email, phone, address, date_of_birth, grade, gpa, enrollment_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (roll_no, name, email, phone, address, dob, grade, gpa, enrollment_date))
            
            conn.commit()
            conn.close()
            return True, "Student added successfully!"
        except sqlite3.IntegrityError:
            return False, "Roll number already exists!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def get_all_students(self):
        """Retrieve all students from the database"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM students ORDER BY roll_no')
            students = cursor.fetchall()
            
            conn.close()
            return students
        except Exception as e:
            return []

    def search_student(self, search_query):
        """Search students by roll number, name, or email"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM students 
                WHERE roll_no LIKE ? OR name LIKE ? OR email LIKE ?
            ''', (f'%{search_query}%', f'%{search_query}%', f'%{search_query}%'))
            
            students = cursor.fetchall()
            conn.close()
            return students
        except Exception as e:
            return []

    def update_student(self, student_id, roll_no, name, email, phone, address, dob, grade, gpa, enrollment_date):
        """Update an existing student's information"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE students
                SET roll_no=?, name=?, email=?, phone=?, address=?, date_of_birth=?, grade=?, gpa=?, enrollment_date=?
                WHERE id=?
            ''', (roll_no, name, email, phone, address, dob, grade, gpa, enrollment_date, student_id))
            
            conn.commit()
            conn.close()
            return True, "Student updated successfully!"
        except sqlite3.IntegrityError:
            return False, "Roll number already exists!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def delete_student(self, student_id):
        """Delete a student from the database"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM students WHERE id=?', (student_id,))
            
            conn.commit()
            conn.close()
            return True, "Student deleted successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"

    def get_student_by_id(self, student_id):
        """Retrieve a specific student by ID"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM students WHERE id=?', (student_id,))
            student = cursor.fetchone()
            
            conn.close()
            return student
        except Exception as e:
            return None
