# this program prompts a user to input a date, if a invalid date is entered the user
# will be notified or else the date will be valid and considered a "magic date"

month = int(input("Enter the month in numeric form: "))
day_of_month = int(input("Enter the day of the month: "))
year = int(input("Enter the year in two digit format: "))

if not(month >= 1 and month <= 12):
    print("Error: invalid day input")

elif not(day_of_month >= 1 and day_of_month <= 31):
    print("Error: invalid day of the month input")

elif not(year >= 0 and year <= 99):
    print("Error: invalid year input")

# program gave an error when I tried to concatnate with only a "+", so I had to convert
# each int variable to a string for the program to properly run!
else:
     print(str(month) + "/" + str(day_of_month) + "/" + str(year))

if month * day_of_month == year:
    print("This is a magic date.")
else:
    print("This is not a magic date.")
