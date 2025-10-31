
def main():
    TOTAL_SALES = 0.0
    daily_sales = [0.0] * 7
    days_of_week = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

    # gets the number of times to loop from the length of the days list
    num_days = len(days_of_week)
    
    for day in range(num_days):
        
        day_name = days_of_week[day]
        
        # ask the user for the sales amount
        prompt = (f"Enter the sales for {day_name}: ")
        
        # turn into back into a float
        sales_amount = float(input(prompt))
        

        daily_sales[day] = sales_amount


        TOTAL_SALES = TOTAL_SALES + sales_amount

    print(f"\nTotal sales for the week: ${TOTAL_SALES:.2f}")
        














main()
