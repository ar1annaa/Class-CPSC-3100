# this program shows the breakdown of an investment period month by month from the inputted information

monthly_investment = float(input("Enter a monthly investment amount: "))


while monthly_investment <= 0:
    print("Error: investment must be a positive number")
    # ask again
    monthly_investment = float(input("Enter a monthly investment amount: "))

# yearly interest rate
yearly_interest_rate = float(input("Enter a yearly interest rate: "))

while yearly_interest_rate <= 0:
    print("Error: yearly interest rate must be a positive number")
    yearly_interest_rate = float(input("Enter a yearly interest rate: "))

# the number of years
investment_years = int(input("Enter how many years to invest: "))

while investment_years <= 0:
    print("Error: investment period must be a positive number of years")
    investment_years = int(input("Enter how many years to invest: "))
    
# calculations 
monthly_interest_rate = (yearly_interest_rate / 100) / 12
total_investment_months = investment_years * 12
total_revenue = 0.0

# for loop calculates the revenue month by month
for month in range(total_investment_months):
    total_revenue += monthly_investment
    interest_earned = total_revenue * monthly_interest_rate
    total_revenue += interest_earned
    
    print(f"Month {month + 1} revenue: {total_revenue}")


print(f"\nAfter {investment_years} years, you will receive a total investment")
print(f"revenue of ${total_revenue:,.2f} at a yearly rate of {yearly_interest_rate}")
