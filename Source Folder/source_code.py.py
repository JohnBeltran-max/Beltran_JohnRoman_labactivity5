import sqlite3

def display_enrollments(cursor):
    cursor.execute('''
        SELECT e.status, s.name, c.course_name 
        FROM Enrollments e
        JOIN Students s ON e.student_id = s.student_id
        JOIN Courses c ON e.course_id = c.course_id
    ''')
    for status, student_name, course_name in cursor.fetchall():
        print(f"[{status}] {student_name}: Enrolled in {course_name}")
    print("-----------------------------------")

def setup_database():
    with sqlite3.connect('lab5_university.db') as conn:
        cursor = conn.cursor()

        cursor.executescript('''
            PRAGMA foreign_keys = ON;
            
            DROP TABLE IF EXISTS Enrollments;
            DROP TABLE IF EXISTS Courses;
            DROP TABLE IF EXISTS Students;
            
            CREATE TABLE Students (
                student_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            );
            
            CREATE TABLE Courses (
                course_id INTEGER PRIMARY KEY,
                course_name TEXT NOT NULL
            );
            
            CREATE TABLE Enrollments (
                enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                course_id INTEGER,
                status TEXT DEFAULT 'Active',
                FOREIGN KEY (student_id) REFERENCES Students (student_id) ON DELETE CASCADE,
                FOREIGN KEY (course_id) REFERENCES Courses (course_id) ON DELETE CASCADE
            );
        ''')

        cursor.executescript('''
            INSERT INTO Students (student_id, name) VALUES 
            (1, 'John Roman'), (2, 'Carl'), (3, 'Vincent');
            
            INSERT INTO Courses (course_id, course_name) VALUES 
            (101, 'Numerical Methods'),
            (102, 'Software Design Laboratory'),
            (103, 'APPLIED ARTIFICIAL INTELLIGENCE');
        ''')
        conn.commit()

        print("case 1: Adding Enrollments")
        
        enrollments_to_add = [
            (1, 101),
            (1, 102),
            (2, 103),
            (3, 103)
        ]
        
        for student_id, course_id in enrollments_to_add:
            cursor.execute("INSERT INTO Enrollments (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
            
            cursor.execute("SELECT name FROM Students WHERE student_id = ?", (student_id,))
            student_name = cursor.fetchone()[0]
            
            cursor.execute("SELECT course_name FROM Courses WHERE course_id = ?", (course_id,))
            course_name = cursor.fetchone()[0]
            
            print(f"Added enrollment: '{student_name}' to {course_name}")
        conn.commit()

        print("\ncase 2: Displaying All Active Enrollments")
        print("--- CPE106L-4 Lab 5 Enrollments ---")
        
        display_enrollments(cursor)

        print("\ncase 3: Dropping a Course and Updating Status")
        
        cursor.execute('''
            UPDATE Enrollments 
            SET status = 'Dropped' 
            WHERE student_id = 1 AND course_id = 102
        ''')
        conn.commit()
        
        print("Enrollment for 'Software Design Laboratory' marked as dropped.\n")
        print("--- CPE106L-4 Lab 5 Enrollments ---")
        
        display_enrollments(cursor)

if __name__ == "__main__":
    setup_database()