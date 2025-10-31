import matplotlib.pyplot as plt

def main():
    
    categories = []
    amounts = []

    try:
        # opens the file and read all lines
        expense_file = open('expense.txt', 'r') 
        expenses_list = expense_file.readlines()
        expense_file.close()
        
        # data processing
        for line in expenses_list:
            

            # stripping the line 
            clean_line = line.strip() 
            
            # finding the position of the first space to separate data
            space_index = clean_line.index(' ') # can raise ValueError if no space
            
             # slicing the string to get the parts
            category = clean_line[:space_index]        # before
            amount_str = clean_line[space_index + 1:]  # after
            
            # number 
            amount_float = float(amount_str) # <-- Can raise ValueError if not a number

            categories.append(category) 
            amounts.append(amount_float)

    # exception Handlers
    except FileNotFoundError:
        print("Error: FileNotFoundError: 'expense.txt' was not found.")
        return 
        
    except ValueError:
        print("Error: ValueError: Data is improperly formatted (missing space or non-numeric amount).")
        return 
    
    except IndexError:
        print("Error: IndexError: A line in the file is missing data components.")
        return 

    # PLOTTING PIE CHART 

    plt.pie(
        amounts, 
        labels=categories, 
        startangle=90 # each slice
    )
    
    plt.title("Monthly Expense Analysis")
    plt.show()


main()
