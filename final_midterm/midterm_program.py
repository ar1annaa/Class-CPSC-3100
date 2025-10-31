
# this program "converts the British imperial units to their international metric equivalents".

# variables

POUND_KILO_CHOICE = 1
GALL_LITER_CHOICE = 2
MILE_KILOMETER_CHOICE = 3
EXIT_CHOICE = 4




def main():

    choice = 0

    while choice != EXIT_CHOICE:
        display_menu()

        try:

            choice = int(input("Enter your choice:"))
            print() # to add some spacing 

            if choice == POUND_KILO_CHOICE:
                pounds_to_kilograms()
            
            elif choice == GALL_LITER_CHOICE:
                gallons_to_liters()
            
            elif choice == MILE_KILOMETER_CHOICE:
                miles_to_kilometers()

            elif choice == EXIT_CHOICE:
                print("Exiting the program..")

            else:
                print("Invalid chocie. Please enter a number between 1 and 4.")

            print() # to add some spacing

        except ValueError: # essential to the function, will not run without it
                print("Invalid input! Please enter a numeric value.")
    


# display menu

def display_menu():
    print("Menu!")
    print("1.) Pounds to Kilograms")
    print("2.) Gallons to Liters")
    print("3.) Miles to Kilometers")
    print("4.) Exit")

# functions for each selection option!

def pounds_to_kilograms():
    try:
        pounds = float(input("Enter the weight in pounds:"))
        kilograms = pounds * 0.453592
        print(f"That's {kilograms:.2f} liters.")

    except ValueError:
            print("Invalid input! Please enter a numeric value.")

def gallons_to_liters():
    try:
        gallons = float(input("Enter the volume in gallons: "))
        liters = gallons * 3.78541
        print(f"That's {liters:.2f} liters.")

    except ValueError:
            print("Invalid input! Please enter a numeric value.")

def miles_to_kilometers():
    try:
        miles = float(input("Enter the distance in miles: "))
        kilometers = miles * 1.60934
        print(f"That's {kilometers:.2f} kilometers")
    
    except ValueError: # essential to each function, will not run without it 
            print("Invalid input! Please enter a numeric value.")


main()
