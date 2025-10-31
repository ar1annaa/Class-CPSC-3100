print("Assigment 2 - CPSC-3310")
LENGTH_DISTANCE = 100 # For Question 3. 

# Question 1
print("\n1.")

# Used float to account for if user enters a decimal 
fahrenheit = float(input("Enter temperature in Fahrenheit: "))

celsius = (fahrenheit - 32) * 5 / 9 # Formula 

print("Temperature in Celsius: ", int(celsius))

# Question 2
print("\n2.")

# convert to a decimal ".0 appropriately
EXAM_WEIGHT = 0.5
ASSIGNMENT_WEIGHT = 0.3
QUIZ_WEIGHT = 0.2

# Used a float to account for if user enters a decimal 
exam1 = float(input("Enter mid-term exam grade: "))
exam2 = float(input("Enter final exam grade: "))

assignment1 = float(input("Enter first assignment grade: "))
assignment2 = float(input("Enter second assignment grade: "))

quiz1 = float(input("Enter first quiz grade: "))
quiz2 = float(input("Enter second quiz grade: "))

# Average formula (item1 + item2) / total
exam_avg = (exam1 + exam2) / 2
assignment_avg = (assignment1 + assignment2) / 2
quiz_avg = (quiz1 + quiz2) / 2


final_grade = (exam_avg * EXAM_WEIGHT) + (assignment_avg *
ASSIGNMENT_WEIGHT) + (quiz_avg * QUIZ_WEIGHT)

print(f"Final grade: {final_grade:.2f}")

#Question 3
print("\n3.")

import turtle

# Setting up Turtle 
turtle.setup(600,500)
turtle.hideturtle()
turtle.fillcolor("pink")
LENGTH_DISTANCE = 100 
turtle.begin_fill()

# Design Format
turtle.left(45)
turtle.forward(LENGTH_DISTANCE)
turtle.right(90)
turtle.forward(LENGTH_DISTANCE)
turtle.left(90)
turtle.forward(LENGTH_DISTANCE)
turtle.right(90)
turtle.forward(LENGTH_DISTANCE)
turtle.right(90)
turtle.forward(LENGTH_DISTANCE)
turtle.right(90)
turtle.forward(LENGTH_DISTANCE)
turtle.left(90)
turtle.forward(LENGTH_DISTANCE)
turtle.right(90)
turtle.forward(LENGTH_DISTANCE)
turtle.end_fill()

# finish
turtle.done()
