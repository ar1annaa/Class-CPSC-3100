
import patient_class
import procedure_class

def main():
    
    # get patient information from the user
    print("--- Enter Patient Information ---")
    first = input("Enter first name: ")
    middle = input("Enter middle name: ")
    last = input("Enter last name: ")
    address = input("Enter address: ")
    city = input("Enter city: ")
    state = input("Enter state (e.g., CA): ")
    zip_code = input("Enter ZIP code: ")
    phone = input("Enter phone number: ")
    e_contact = input("Enter emergency contact name: ")
    e_phone = input("Enter emergency contact phone: ")

    
    patient = patient_class.Patient(first, middle, last, \
                      address, city, state, zip_code, \
                      phone, e_contact, e_phone)
    
    # LIST to hold the procedures
    procedure_list = []
    
    # This is my way to ask the user how many procedures they want to meet the flexible requirment for the assigment 
    num_procedures = int(input("\nHow many procedures to enter?\n "))
    
    for num in range(num_procedures):
        
        # Get input for one procedure
        proc_name = input("Enter procedure name: ")
        proc_date = input("Enter procedure date (e.g., 1/1/2020): ")
        practitioner = input("Enter practitioner name: ")
        charge = float(input("Enter charge: "))
        
        # new procedure object
        new_procedure = procedure_class.Procedure(proc_name, proc_date, practitioner, charge)
        
        
        procedure_list.append(new_procedure)
        
    



main()