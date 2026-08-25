import sqlite3

def run_lab_activity():
    conn = sqlite3.connect(':memory:') 
    cursor = conn.cursor()

    cursor.executescript('''
        PRAGMA foreign_keys = ON;

        CREATE TABLE Students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL
        );

        CREATE TABLE Courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL
        );

        CREATE TABLE Enrollments (
            enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            course_id INTEGER,
            status TEXT DEFAULT 'Active',
            FOREIGN KEY (student_id) REFERENCES Students(student_id),
            FOREIGN KEY (course_id) REFERENCES Courses(course_id)
        );
    ''')

    cursor.executescript('''
        INSERT INTO Students (student_name) VALUES ('John Roman'), ('Carl'), ('Vincent');
        INSERT INTO Courses (course_name) VALUES ('Numerical Methods'), ('Software Design Laboratory'), ('APPLIED ARTIFICIAL INTELLIGENCE');
    ''')

    print("case 1: Adding Enrollments")
    enrollments_to_add = [
        (1, 1),
        (1, 2),
        (2, 3),
        (3, 3)
    ]
    
    for s_id, c_id in enrollments_to_add:
        cursor.execute("INSERT INTO Enrollments (student_id, course_id) VALUES (?, ?)", (s_id, c_id))
        
        cursor.execute("SELECT student_name FROM Students WHERE student_id = ?", (s_id,))
        s_name = cursor.fetchone()[0]
        cursor.execute("SELECT course_name FROM Courses WHERE course_id = ?", (c_id,))
        c_name = cursor.fetchone()[0]
        print(f"Added enrollment: '{s_name}' to {c_name}")
        
    def display_enrollments():
        cursor.execute('''
            SELECT e.status, s.student_name, c.course_name
            FROM Enrollments e
            JOIN Students s ON e.student_id = s.student_id
            JOIN Courses c ON e.course_id = c.course_id
        ''')
        for row in cursor.fetchall():
            print(f"[{row[0]}] {row[1]}: Enrolled in {row[2]}")
        print("-------------------------------------------")

    print("\ncase 2: Displaying All Active Enrollments")
    print("--- CPE106L-4 Lab 5 Enrollments ---")
    display_enrollments()
    
    print("\ncase 3: Dropping a Course and Updating Status")
    
    cursor.execute('''
        UPDATE Enrollments 
        SET status = 'Dropped' 
        WHERE student_id = (SELECT student_id FROM Students WHERE student_name = 'John Roman') 
        AND course_id = (SELECT course_id FROM Courses WHERE course_name = 'Software Design Laboratory')
    ''')
    print("Enrollment for 'Software Design Laboratory' marked as dropped.\n")
    
    print("--- CPE106L-4 Lab 5 Enrollments ---")
    display_enrollments()
    
    conn.close()

if __name__ == '__main__':
    run_lab_activity()