def main():
 
   # empty dictionary to store counts
    word_counts = {}

    # get the file name
    file_name = input("Enter the name of the input file: ")

    # try-except block to handle file errors
    try:
        with open(file_name, 'r') as file:

            all_text = file.read()
            word_list = all_text.split()

            for word in word_list:
                
                clean_word = word.lower()
                
                if clean_word:
                 
                    if clean_word in word_counts:
                     
                        word_counts[clean_word] += 1 
                    else:
                        
                        word_counts[clean_word] = 1

        # Header
        print("Word                      Occurrences \n-----------------------------------------------------")
        
     
        for word, count in word_counts.items():
            print(f"{word:<26}{count:>11}")  # i used 26 and 11 to space the words 26 characters to the right and 11 spaces to the left, after throubleshotting and researching i was able to get the aligment correct 

    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")



main()