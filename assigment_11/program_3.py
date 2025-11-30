class Employee:
    def __init__(self, name, emp_type):
        self.name = name
        self.emp_type = emp_type

    def calculate_monthly_pay(self):
        pass

class SalariedEmployee(Employee):
    def __init__(self, name, annual_salary):

        Employee.__init__(self, name, "SalariedEmployee")
        self.annual_salary = annual_salary

    def calculate_monthly_pay(self):
        return self.annual_salary / 12

class HourlyEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        Employee.__init__(self, name, "HourlyEmployee")
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked # assmuning that this is for each month 

    def calculate_monthly_pay(self):
        return self.hourly_rate * self.hours_worked

class CommissionEmployee(Employee):
    def __init__(self, name, monthly_base, sales, commission_rate):
        Employee.__init__(self, name, "CommissionEmployee")
        self.monthly_base = monthly_base
        self.sales = sales
        self.commission_rate = commission_rate

    def calculate_monthly_pay(self):
        return self.monthly_base + (self.sales * self.commission_rate)
    
def setup_data():

  # creating all employee objects and the department dictionary
    alice = CommissionEmployee("Alice", 2000, 5000, 0.10) 
    bob = SalariedEmployee("Bob", 48000)                 
    tiana = SalariedEmployee("Tiana", 54000)                
    charlie = HourlyEmployee("Charlie", 30, 160)            

    diane = SalariedEmployee("Diane", 60000)  # 60000 / 12 = 5000

    pay_system = {
        "Sales": [alice, bob, tiana],
        "Engineering": [charlie],
        "HR": [diane] 
    }
    
    # returns the completed dictionary
    return pay_system

def main():
 
    pay_system = setup_data()

    print("Monthly Payroll by Department:")
    
    for dept_name, employee_list in pay_system.items():
        print(f"\nDepartment: {dept_name}")
        
        department_total = 0.0
        
        for emp in employee_list:
            
            monthly_pay = emp.calculate_monthly_pay()
            department_total += monthly_pay
            
            print(f"{emp.name} ({emp.emp_type}): ${monthly_pay:.2f}")
            
        print(f"Total Payroll: ${department_total:.2f}")


if __name__ == "__main__":
    main()