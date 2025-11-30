import random


def main():

    CORRECT_COUNT = 0
    INCORRECT_COUNT = 0 

    state_and_capital = {'Illinois':'Springfield', 'California':'Sacramento','Ohio':'Columbus','New York':'Albany',
                         'Georgia':'Atlanta','North Carolina':'Raleigh','Arizona':'Phoenix',
                         'Winconsin':'Madison','Texas':'Austin','Mississippi':'Jackson'}

    # a list of all the states (the keys) 
    state_list = list(state_and_capital.keys())
    
    # finding out how many states are in the list.
    last_index = len(state_list) - 1

    while True:
        # random index number from 0 to the last index
        random_index = random.randint(0, last_index)
        
        # i used the index to get the state name from the list
        selected_state = state_list[random_index]
        
    
        correct_answer = state_and_capital[selected_state]
        
        
        user_guess = input(f"What is the capital of {selected_state}? (or enter 0 to quit): ")
        
        if user_guess == '0':
            break 
        
        if user_guess == correct_answer:
            print("That is correct.")
            CORRECT_COUNT += 1
        else:
            print("That is incorrect.")
            INCORRECT_COUNT += 1

    print(f"\nYou had {CORRECT_COUNT} correct responses and {INCORRECT_COUNT} incorrect responses!")



if __name__ == "__main__":
    main()
  

   


    
