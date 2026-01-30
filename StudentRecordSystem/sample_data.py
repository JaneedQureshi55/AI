"""
Sample data script to populate the database with test records.
Run this script once to add sample students to the database.
"""

from database import StudentDatabase

def add_sample_data():
    """Add sample student records to the database"""
    db = StudentDatabase()
    
    sample_students = [
        ("STU001", "Aisha Khan", "aisha.khan@school.com", "555-0101", "123 Main St", "2005-03-15", "10", 3.8, "2023-09-01"),
        ("STU002", "Ahmed Hassan", "ahmed.hassan@school.com", "555-0102", "456 Oak Ave", "2005-06-22", "10", 3.5, "2023-09-01"),
        ("STU003", "Zainab Ali", "zainab.ali@school.com", "555-0103", "789 Pine Rd", "2005-01-10", "9", 3.7, "2023-09-01"),
        ("STU004", "Fatima Malik", "fatima.malik@school.com", "555-0104", "321 Elm St", "2005-11-05", "10", 3.9, "2023-09-01"),
        ("STU005", "Omar Ahmed", "omar.ahmed@school.com", "555-0105", "654 Maple Ave", "2006-02-14", "9", 3.3, "2023-09-01"),
        ("STU006", "Hana Noor", "hana.noor@school.com", "555-0106", "987 Cedar Ln", "2005-07-20", "11", 4.0, "2023-09-01"),
        ("STU007", "Karim Hassan", "karim.hassan@school.com", "555-0107", "147 Birch St", "2005-12-03", "10", 3.6, "2023-09-01"),
        ("STU008", "Layla Rashid", "layla.rashid@school.com", "555-0108", "258 Spruce Ave", "2005-04-18", "9", 3.4, "2023-09-01"),
        ("STU009", "Mustafa Khan", "mustafa.khan@school.com", "555-0109", "369 Walnut Rd", "2006-05-25", "10", 3.7, "2023-09-01"),
        ("STU010", "Noor Ibrahim", "noor.ibrahim@school.com", "555-0110", "741 Hickory St", "2005-09-09", "11", 3.95, "2023-09-01"),
    ]
    
    for student in sample_students:
        success, message = db.add_student(*student)
        if success:
            print(f"✓ Added: {student[1]}")
        else:
            print(f"✗ Failed: {student[1]} - {message}")
    
    print("\nSample data loading complete!")
    print(f"Total records in database: {len(db.get_all_students())}")

if __name__ == "__main__":
    add_sample_data()
