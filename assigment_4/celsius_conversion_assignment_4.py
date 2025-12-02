# this program converts celsius to fahrenheit and outputs both from 0- the number entered

#input
celsius = int(input("Enter a celsius degree: "))

# setup

print("Celsius\tFahrenheit")
print("-------------------")

# iteration

for celsius_degree in range(celsius + 1):
    fahrenheit = (celsius_degree * 9/5) + 32

    print(f"{celsius_degree}\t{fahrenheit:.1f}")

