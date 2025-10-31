import random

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

    except Exception as e:
        print(f"An unexpected error occurred: {e}") # file wouldnt run without exception

main()
            
