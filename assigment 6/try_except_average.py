import random

# previous code from 1st program

def main():
    
    # prompt the user
    user_file = input("Enter the name of the file to which results should be written: ")

    try:
        user_num = int(input("Enter the number of random numbers to be written to the file: "))
        
        
        with open(user_file, 'w') as file:
            
            for num in range(user_num):
                random_number = random.randint(1, 500) # i used up to 500 since directions didnt give a end value
                file.write(str(random_number) + '\n')
                
        
        print(f"Writing file completes! :)")
        
     # EXCEPTION #1 
    except Exception as e:
        print(f"An unexpected error occurred: {e}") # file wouldnt run without this exception

# end of code from 1st program

# program #2 code

    file_name = input("Enter the name of the file to read: ")
    
    total = 0
    count = 0  # variable to count the number of lines/numbers

    try:
        # open the file for reading 
        with open(file_name, 'r') as file:
            for line in file:
                try:
                    # remove whitespace
                    number = int(line.strip())
                    
                    
                    total += number
                    
                    # increment the count for each number read
                    count += 1
                  
                # EXCEPTION #2
                except ValueError:
                    # Non-numeric data found in the file
                    print("Non-numeric data found in the file")
                    break
        
        # checks for empty file
        if count == 0:
            print("The file is empty. Cannot calculate an average.")
            
        else:
            # Calculate the average
            average = total / count
            
            # Display the final average
            print(f"Average: {average}")
            
     # EXCEPTION #3
    except FileNotFoundError:
        print("File for reading is not found")
        
    except Exception as e:
        # SAME AS EXCPETION #1 - general exception handler
        print("An error occurred")

main()
