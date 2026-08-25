PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS Students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Courses (
    course_id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS Enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    status TEXT DEFAULT 'Active',
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);

-- Insert baseline data
INSERT INTO Students (student_name) VALUES ('John Roman'), ('Carl'), ('Vincent');
INSERT INTO Courses (course_name) VALUES ('Numerical Methods'), ('Software Design Laboratory'), ('APPLIED ARTIFICIAL INTELLIGENCE');