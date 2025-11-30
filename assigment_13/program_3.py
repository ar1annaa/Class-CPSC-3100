import sqlite3

DB_name = 'college_registration.db'

class Class_Reg:
    def __init__(self, student, course):
        self.__student = student 
        self.__course = course 
        
    def get_student(self):
        return self.__student
    
    def get_course(self):
        return self.__course

