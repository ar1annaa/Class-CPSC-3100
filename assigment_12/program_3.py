import sqlite3
DB_name = 'college_registration.db'

# Numbers for Menu 
MIN_CHOICE = 1
MAX_CHOICE = 7  
ADD_STUDENT = 1
ADD_COURSE = 2
ENROLL_STUDENT = 3
VIEW_ALL_ENROLLMENTS = 4
VIEW_STUDENTS_IN_COURSE = 5
VIEW_COURSES_BY_STUDENT = 6 
EXIT = 7 

# Core Data Classes

class Enrollment:
    def __init__(self, student, course):
        self.__student = student 
        self.__course = course 
        
    def get_student(self):
        return self.__student
    
    def get_course(self):
        return self.__course
    
class Student:
    def __init__(self, student_name, major, student_id=None):
        self.__id = student_id 
        self.__student_name = student_name
        self.__major = major

    def get_id(self):
        return self.__id
    
    def get_name(self):
        return self.__student_name
    
    def get_major(self):
        return self.__major

class Course:
    def __init__(self, title, department, course_id=None):
        self.__course_id = course_id 
        self.__title = title 
        self.__department = department

    def get_id(self):
        return self.__course_id
    
    def get_title(self):
        return self.__title
    
    def get_department(self):
        return self.__department
    
# -CollegeManager Class
class CollegeManager:
    def __init__(self, db_name):
        self.db_name = db_name
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cur = self.conn.cursor()
        except sqlite3.Error as err:
            print(f"DB Connection Error: {err}")
            self.conn = None
            self.cur = None
            
        self.create_tables_if_not_exists()
    
    def create_tables_if_not_exists(self):
        if not self.cur: return
        try:
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS Students (
                    StudentID INTEGER PRIMARY KEY,
                    Name TEXT NOT NULL,
                    Major TEXT NOT NULL
                );
            """)
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS Courses (
                    CourseID INTEGER PRIMARY KEY,
                    Title TEXT NOT NULL,
                    Department TEXT NOT NULL
                );
            """)
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS Enrollments (
                    StudentID INTEGER NOT NULL,
                    CourseID INTEGER NOT NULL,
                    PRIMARY KEY (StudentID, CourseID),
                    FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
                    FOREIGN KEY (CourseID) REFERENCES Courses(CourseID)
                );
            """)
            self.conn.commit()
        except sqlite3.Error as err:
            print(f"DB Error creating tables: {err}")
    
    # Save All Changes and Close at the End
    def close_connection(self):
        if self.conn:
            self.conn.commit() 
            self.conn.close()
            print("Database connection closed.")

    # --- CRUD Methods 
    def add_student(self, student):
        if not self.cur: return
        try:
            self.cur.execute('INSERT INTO Students (Name, Major) VALUES (?, ?)',
                        (student.get_name(), student.get_major()))
            print(f"Student added.")
        except sqlite3.Error as err:
            print(f"DB Error adding student: {err}")
            
    def add_course(self, course):
        if not self.cur: return
        try:
            self.cur.execute('INSERT INTO Courses (Title, Department) VALUES (?, ?)',
                        (course.get_title(), course.get_department()))
            print(f"Course added.")
        except sqlite3.Error as err:
            print(f"DB Error adding course: {err}")

    # Helper methods 
    def student_exists(self, student_id):
        if not self.cur: return False
        try:
            self.cur.execute("SELECT StudentID FROM Students WHERE StudentID = ?", (student_id,))
            return len(self.cur.fetchall()) > 0
        except sqlite3.Error as err:
            print(f"DB Error checking student: {err}")
            return False 

    def course_exists(self, course_id):
        if not self.cur: return False
        try:
            self.cur.execute("SELECT CourseID FROM Courses WHERE CourseID = ?", (course_id,))
            return len(self.cur.fetchall()) > 0
        except sqlite3.Error as err:
            print(f"DB Error checking course: {err}")
            return False

    # Enrollment Methods
    def enroll_student(self, student_id, course_id):
        if not self.student_exists(student_id):
            print(f"Error: Student {student_id} not found.")
            return
        
        if not self.course_exists(course_id):
            print(f"Error: Course {course_id} not found.")
            return
         
        try:
            self.cur.execute('INSERT INTO Enrollments (StudentID, CourseID) VALUES (?, ?)',
                        (student_id, course_id))
            print("Enrollment added!")

        except sqlite3.IntegrityError:
            print("Warning: Already enrolled.")
        except sqlite3.Error as err:
            print(f"DB Error enrolling: {err}")
            
    # Display Methods

    def view_all_students(self):
        print("\n--- Students ---")
        try:
            self.cur.execute("SELECT * FROM Students")
            rows = self.cur.fetchall()
            for r in rows:
                print(f"ID: {r[0]}, Name: {r[1]}, Major: {r[2]}")
            print("---------------")
        except sqlite3.Error as err:
            print(f"DB Error: {err}")

    def view_all_courses(self):
        print("\n--- Courses ---")
        try:
            self.cur.execute("SELECT * FROM Courses")
            rows = self.cur.fetchall()
            for r in rows:
                print(f"ID: {r[0]}, Title: {r[1]}, Dept: {r[2]}")
            print("---------------")
        except sqlite3.Error as err:
            print(f"DB Error: {err}")

    def view_all_enrollments(self):
        print("\nAll Enrollments:")
        try:
            self.cur.execute("""
                SELECT S.Name, C.Title, C.Department
                FROM Enrollments E
                JOIN Students S ON E.StudentID = S.StudentID
                JOIN Courses C ON E.CourseID = C.CourseID
                ORDER BY S.Name
            """)
            results = self.cur.fetchall()
            for row in results:
                print(f"Student: {row[0]:<20} Course: {row[1]}")
            return len(results)
        except sqlite3.Error as err:
            print(f"DB Error: {err}")
            return 0

    def view_students_by_course(self, course_id):
        try:
            self.cur.execute("SELECT Title FROM Courses WHERE CourseID = ?", (course_id,))
            course_row = self.cur.fetchone()
            
            if not course_row:
                print(f"Error: Course {course_id} not found.")
                return

            print(f"Students Taking This Course:")
            print(f"Course: {course_row[0]}")
            
            self.cur.execute("""
                SELECT S.Name 
                FROM Students S
                JOIN Enrollments E ON S.StudentID = E.StudentID
                WHERE E.CourseID = ?
            """, (course_id,))
            
            rows = self.cur.fetchall()
            for r in rows:
                print(f"- {r[0]}")
                    
        except sqlite3.Error as err:
            print(f"DB Error: {err}")

    def view_courses_by_student(self, student_id):
        print(f"\n--- COURSES FOR STUDENT ---")
        if not self.student_exists(student_id):
            print(f"Error: Student not found.")
            return

        try:
            self.cur.execute("""
                SELECT C.CourseID, C.Title, C.Department
                FROM Enrollments E
                JOIN Courses C ON E.CourseID = C.CourseID
                WHERE E.StudentID = ?
            """, (student_id,))

            results = self.cur.fetchall()

            for row in results:
                print(f"ID: {row[0]}, Title: {row[1]}, Dept: {row[2]}")
            return len(results)
            
        except sqlite3.Error as err:
            print(f"DB Error: {err}")

# Standalone Functions

def display_menu():
    print('\n----- College Registration Menu -----')
    print('1. Add a Student')
    print('2. Add a Course')
    print('3. Enroll a Student in a Course')
    print('4. View All Enrollments')
    print('5. View Students in a Course')
    print('6. View All Courses for a Student') 
    print('7. Exit')

def get_menu_choice():
    while True:
        try:
            choice = int(input(f'Enter your choice: ')) 
            if MIN_CHOICE <= choice <= MAX_CHOICE:
                return choice
            else:
                print(f'Valid choices are {MIN_CHOICE} through {MAX_CHOICE}.')
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    manager = CollegeManager(DB_name) 
    
    choice = 0
    while choice != EXIT:
        display_menu()
        choice = get_menu_choice()

        if choice == ADD_STUDENT:
            print('Add a Student')
            name = input('Student Name: ')
            major = input('Major: ')
            new_student = Student(name, major)
            manager.add_student(new_student)
            
        elif choice == ADD_COURSE:
            print('Add a Course')
            title = input('Course Title: ')
            department = input('Department: ')
            new_course = Course(title, department)
            manager.add_course(new_course)
            
        elif choice == ENROLL_STUDENT:
            print('\nEnroll a Student in a Course')
            manager.view_all_students()
            manager.view_all_courses()
            student_id = input('Enter StudentID: ')
            course_id = input('Enter CourseID: ')
            manager.enroll_student(student_id, course_id)
            
        elif choice == VIEW_ALL_ENROLLMENTS:
            manager.view_all_enrollments()
            
        elif choice == VIEW_STUDENTS_IN_COURSE:
            manager.view_all_courses()
            course_id = input('Enter CourseID: ')
            manager.view_students_by_course(course_id)
            
        elif choice == VIEW_COURSES_BY_STUDENT:
            manager.view_all_students()
            student_id = input('Enter StudentID: ')
            manager.view_courses_by_student(student_id)
            
    manager.close_connection()

if __name__ == '__main__': 
    main()