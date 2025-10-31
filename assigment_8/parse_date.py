def main():

    user_date = input("Enter a date in the format mm/dd/yyyy: ")

    month_names = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']

    user_date_list = user_date.split('/')

    # gets the month from the string 
    month_string = user_date_list[0]

    month_number = int(month_string)

    # subtracts 1 to get the right index 
    month_index = month_number - 1

    # use the new index to get the name from list
    month_name = month_names[month_index]

    
    # day and year 
    day = user_date_list[1]
    year = user_date_list[2]

    print(f"Date: {month_name} {day}, {year}")


main()
