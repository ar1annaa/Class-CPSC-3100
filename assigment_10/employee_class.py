class Employee:

    def __init__(self, employee_id, name, department, title):

        
        self.__employee_id = employee_id
        self.__name = name
        self.__department = department
        self.__title = title

    # MUTATORS

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id
        
    def set_name(self, name):
        self.__name = name
        
    def set_department(self, department):
        self.__department = department
        
    def set_title(self, title):
        self.__title = title

    # ACCESSORS
    
    def get_employee_id(self):
        return self.__employee_id
        
    def get_name(self):
        return self.__name
        
    def get_department(self):
        return self.__department
        
    def get_title(self):
        return self.__title

    
    def __str__(self):
        return f"Name: {self.__name}\n" \
               f"ID: {self.__employee_id}\n" \
               f"Department: {self.__department}\n" \
               f"Title: {self.__title}"
    