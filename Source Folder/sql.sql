-- 1. Table Creation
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

-- 2. Data Insertion (Case 1)
INSERT INTO Students (student_name) VALUES 
('John Roman'), 
('Carl'), 
('Vincent');

INSERT INTO Courses (course_name) VALUES 
('Numerical Methods'), 
('Software Design Laboratory'), 
('APPLIED ARTIFICIAL INTELLIGENCE');

INSERT INTO Enrollments (student_id, course_id) VALUES 
(1, 1),
(1, 2),
(2, 3),
(3, 3);

-- 3. Displaying All Active Enrollments (Case 2)
SELECT e.status, s.student_name, c.course_name
FROM Enrollments e
JOIN Students s ON e.student_id = s.student_id
JOIN Courses c ON e.course_id = c.course_id;

-- 4. Dropping a Course and Updating Status (Case 3)
UPDATE Enrollments 
SET status = 'Dropped' 
WHERE student_id = (SELECT student_id FROM Students WHERE student_name = 'John Roman') 
AND course_id = (SELECT course_id FROM Courses WHERE course_name = 'Software Design Laboratory');

-- 5. Displaying Updated Enrollments
SELECT e.status, s.student_name, c.course_name
FROM Enrollments e
JOIN Students s ON e.student_id = s.student_id
JOIN Courses c ON e.course_id = c.course_id;