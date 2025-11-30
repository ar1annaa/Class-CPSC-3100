import pickle 

# constants 
LOOK_UP = 1 
ADD = 2 
DELETE = 3 
QUIT = 4 

def load_data():
    try:
        with open('emaill.dat', 'rb') as file:
            return pickle.load(file)
        
    except FileNotFoundError:
        print("No file found. try putting in another name!")
        return {}
    except EOFError:
        print("File is empty. Starting with a new email list.")
        return {}
    
def save_data(email_data):
    with open('email.dat', 'wb') as file:
        pickle.dump(email_data, file)
    
def lookup_email(email_data):
    name = input("Enter a name: ")
    # get() to safely retrieve the name. It returns None if not found.
    email = email_data.get(name)

    if email:
        print(f"Email for {name}: {email}")
    else:
        print("The specified name was not found.")

def add_email(email_data):
    name = input("Enter name: ")
    email = input("Enter email address: ")

    # add a new entry or update an existing one
    email_data[name] = email
    print("Name and address have been added")

def delete_email(email_data):
    name = input("Enter a name to delete: ")

    if name in email_data:
        del email_data[name]
        print(f"{name} has been deleted.")
    else:
        print(f"{name} was not found.")

def main():

    email_data = load_data()

    user_choice = 0

    while user_choice != QUIT:
        print("\nMenu!-------------------------------------------------\n")
        print("1. Look up an email address")
        print("2. Add a new name and email address")
        print("3. Delete a name and email address")
        print("4. Quit the proam!")

        try:
            choice = int(input("\n Enter your choice: "))
        except ValueError: 
            print("Invalid input. Please enter a number.")
            continue

        # handeling the user choice 
        if choice == LOOK_UP:
            lookup_email(email_data)
        elif choice == ADD:
            add_email(email_data)    
        elif choice == DELETE:
            delete_email(email_data) 
        elif choice == QUIT:
            print("Saving data and quitting...")
            save_data(email_data)
        else:
            print("Invalid choice. Please select from the menu.")



main()


























main()