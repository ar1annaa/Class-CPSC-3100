import sqlite3
DB_name = 'inventory.db' 

MIN_CHOICE = 1
MAX_CHOICE = 5
CREATE = 1
READ = 2
UPDATE = 3
DELETE = 4
EXIT = 5

# InventoryManager Class for Encapsulation -- FOR Bullet 2
class InventoryManager:
    def __init__(self, db_name):
        self.db_name = db_name
        self.create_table_if_not_exists() 

    def create_table_if_not_exists(self):
        try:
            with sqlite3.connect(self.db_name) as conn:
                cur = conn.cursor()
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS Inventory (
                        ItemID INTEGER PRIMARY KEY,
                        ItemName TEXT NOT NULL,
                        Price REAL NOT NULL
                    );
                """)
                conn.commit()
        except sqlite3.Error as err:
            print(f"Error creating table: {err}")

    # i changed the original database helper functions to  now  be methods
    def insert_row(self, name, price):
        try:
            with sqlite3.connect(self.db_name) as conn:
                cur = conn.cursor()
                cur.execute('''INSERT INTO Inventory (ItemName, Price)
                               VALUES (?, ?)''',
                            (name, price))
                conn.commit()
        except sqlite3.Error as err:
            print('Database Error', err)

    def display_item(self, name):
        results = []
        try:
            with sqlite3.connect(self.db_name) as conn:
                cur = conn.cursor()
                cur.execute('''SELECT ItemID, ItemName, Price FROM Inventory
                               WHERE lower(ItemName) == ?''',
                            (name.lower(),))
                results = cur.fetchall()

                for row in results:
                    print(f'ID: {row[0]:<3} Name: {row[1]:<15} Price: {row[2]:<6}')

        except sqlite3.Error as err:
            print('Database Error', err)
            
        return len(results)

    def update_row(self, item_id, name, price):
        try:
            with sqlite3.connect(self.db_name) as conn:
                cur = conn.cursor()
                cur.execute('''UPDATE Inventory
                               SET ItemName = ?, Price = ?
                               WHERE ItemID == ?''',
                            (name, price, item_id))
                conn.commit()
                return cur.rowcount
        except sqlite3.Error as err:
            print('Database Error', err)
            return 0

    def delete_row(self, item_id):
        try:
            with sqlite3.connect(self.db_name) as conn:
                cur = conn.cursor()
                cur.execute('''DELETE FROM Inventory
                               WHERE ItemID == ?''',
                            (item_id,))
                conn.commit()
                return cur.rowcount
        except sqlite3.Error as err:
            print('Database Error', err)
            return 0


def display_menu():
    print('\n----- Inventory Menu -----')
    print('1. Create a new item')
    print('2. Read an item')
    print('3. Update an item')
    print('4. Delete an item')
    print('5. Exit the program')

def get_menu_choice():
    while True: # added validation loop for better optimization 
        try:
            choice = int(input('Enter your choice: '))
            if MIN_CHOICE <= choice <= MAX_CHOICE:
                return choice
            else:
                print(f'Valid choices are {MIN_CHOICE} through {MAX_CHOICE}.')
        except ValueError:
            print("Invalid input. Please enter a number.")

def create(manager): # takes manager
    print('Create New Item')
    name = input('Item Name: ')
    
    # ensures price is a valid float
    while True:
        price_str = input('Price: ')
        try:
            price = float(price_str)
            break
        except ValueError:
            print(" Invalid price entered. Please enter a number.")
            
    manager.insert_row(name, price) # calls manager method again

def read(manager): # takes manager
    name = input('Enter an item name to search for: ')
    num_found = manager.display_item(name) # calls manager method
    print(f'{num_found} row(s) found.')
    return num_found

def update(manager): # takes manager
    read(manager) # passes manager to read()
    
    # NEW! error handling for Item ID input
    while True:
        try:
            selected_id = int(input('Select an Item ID to update: '))
            break
        except ValueError:
            print(" Invalid ID entered. Please enter a whole number.")

    name = input('Enter the new item name: ')
    
    # NEW! ensures new price is a valid float
    while True:
        price_str = input('Enter the new price: ')
        try:
            price = float(price_str)
            break
        except ValueError:
            print(" Invalid price entered. Please enter a number.")
            
    num_updated = manager.update_row(selected_id, name, price) # Calls manager method
    print(f'{num_updated} row(s) updated.')

def delete(manager): # NEW! takes manager
    read(manager) # NEW! asses manager to read()

    # NEW! error Handling for Item ID input
    while True:
        try:
            selected_id = int(input('Select an Item ID to delete: '))
            break
        except ValueError:
            print("Invalid ID entered. Please enter a whole number.")
            
    sure = input('Are you sure you want to delete this item? (y/n) ')
    if sure.lower() == 'y':
        num_deleted = manager.delete_row(selected_id) # Calls manager method
        print(f'{num_deleted} row(s) deleted.')

def main():
    # NEW!  manager here to create the table and manage operations
    manager = InventoryManager(DB_name) 
    
    choice = 0
    while choice != EXIT:
        display_menu()
        choice = get_menu_choice()

        # Pass the manager instance to the action functions
        if choice == CREATE:
            create(manager)
        elif choice == READ:
            read(manager)
        elif choice == UPDATE:
            update(manager)
        elif choice == DELETE:
            delete(manager)

if __name__ == '__main__':
    main()