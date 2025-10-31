# this program converts kilometers to miles

# "Global constant for the coefficient for the unit kilometer-mile conversion."
KILOMETERS_TO_MILES = 0.621371

def main():
    input_kilometers = int(input("Enter the distance in kilometers: "))
    show_miles(input_kilometers)

def show_miles(x):
    miles = x * KILOMETERS_TO_MILES
    print(f"The conversion of {x:} kilometers is {miles:.2f} miles.")

main()
