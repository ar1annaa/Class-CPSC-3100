

def main():
    TOTAL_PRECIPITATION = 0.0
    precipitation = [0.0] * 12
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

    num_months = len(months) # length of months

    for index in range(num_months):

        month_name = months[index]

        rainfall_prompt = (f"Enter the rainfall for {month_name}: ")

        # turn into a float for proper calculation
        rainfall_amount = float(input(rainfall_prompt))

        # sets the precipitation amount for the specfic month
        precipitation[index] = rainfall_amount
        
        TOTAL_PRECIPITATION += rainfall_amount
    
    # calculate the average 
    average_precipitation = TOTAL_PRECIPITATION / num_months
    
    # print results
    print(f"\nTotal rainfall: {TOTAL_PRECIPITATION:.2f} ")
    print(f"Average monthly precipitation: {average_precipitation:.2f}")

    # high and low precipitation ---
    
    highest_rainfall = max(precipitation)
    lowest_rainfall = min(precipitation)

    # (position) of those values
    highest_index = precipitation.index(highest_rainfall)
    lowest_index = precipitation.index(lowest_rainfall)
    # for this -> 
    # index to get the month name
    highest_month = months[highest_index]
    lowest_month = months[lowest_index]

    # print the final results
    print(f"Highest rainfall: {highest_month} with {highest_rainfall:.1f} inches")
    print(f"Lowest rainfall: {lowest_month} with {lowest_rainfall:.1f} inches") 
        
    
main()
