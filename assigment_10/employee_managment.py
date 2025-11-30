
import pickle
import employee_class


FILENAME = "employee_directory.dat"

# global constants for menu choices 
LOOK_UP = 1
ADD = 2
CHANGE = 3
DELETE = 4
QUIT = 5

def load_employees():
    
    try:
        with open(FILENAME, 'rb') as file:

            employees = pickle.load(file)

    except FileNotFoundError:
        employees = {}
    
    return employees

def save_employees(employees):
    
    with open(FILENAME, 'wb') as file:
        pickle.dump(employees, file)

def display_menu():
    
    print("\n--- Employee Management Menu! ---")
    print(f"1. Look up an employee")
    print(f"2. Add a new employee")
    print(f"3. Change an existing employee")
    print(f"4. Delete an employee")
    print(f"5. Quit the program")
    
    
    choice = int(input("\nEnter your choice: "))
    
    # validate the choice
    while choice < LOOK_UP or choice > QUIT:
        choice = int(input("Enter a valid choice (1-5): "))
        
    return choice


def lookup_employee(employees):
    emp_id = input("Enter employee ID number: ")
    employee = employees.get(emp_id)
    if employee:
        print("\nEmployee Found!")
        print(employee)
    else:
        print("Employee ID not found.")

def add_employee(employees):
    emp_id = input("Enter employee ID number: ")
    if emp_id in employees:
        print("Error: Employee ID already exists.")
    else:
        name = input("Enter employee name: ")
        department = input("Enter department: ")
        title = input("Enter title: ")
        new_employee = employee_class.Employee(emp_id, name, department, title)
        employees[emp_id] = new_employee
        print("Employee successfully added.")


def change_employee(employees):
    emp_id = input("Enter employee ID number: ")
    if emp_id in employees:

        employee = employees[emp_id]

        print(f"Updating information for: {employee.get_name()}")
        new_name = input("Enter new name: ")
        new_dept = input("Enter new department: ")
        new_title = input("Enter new title: ")
        
        employee.set_name(new_name)
        employee.set_department(new_dept)
        employee.set_title(new_title)
        
        print("Employee information updated.")
    else:
        print("Employee ID not found.")

def delete_employee(employees):

    emp_id = input("Enter employee ID number: ")

    if emp_id in employees:
        del employees[emp_id]
        print("Employee successfully deleted.")
    else:
        print("Employee ID not found.")

def main():
    
    employees = load_employees()
    
    while True:
        # choice from the menu function
        choice = display_menu()
        
        if choice == LOOK_UP:
            lookup_employee(employees)
        elif choice == ADD:
            add_employee(employees)
        elif choice == CHANGE:
            change_employee(employees)
        elif choice == DELETE:
            delete_employee(employees)
        elif choice == QUIT:
            save_employees(employees)
            print("Saving employee data... :)")
            break


main()