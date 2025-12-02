import turtle

 

def triangle(list_of_coords, color_code):
    

    turtle.fillcolor(color_code)

    turtle.pencolor(color_code)

    turtle.penup()

    turtle.goto(list_of_coords[0])

    turtle.pendown()

    turtle.begin_fill()

    turtle.goto(list_of_coords[1])

    turtle.goto(list_of_coords[2])

    turtle.goto(list_of_coords[0])

    turtle.end_fill()

 

def main():

    turtle.setup(800, 600)

    turtle.speed(2)

    turtle.hideturtle()

 

    # coordinates for the red triangle

    red_coords = [(0, 0), (100, 0), (0, -100)]

    # coordinates for the green triangle

    green_coords = [(0, 0), (-100, 0), (0, -100)]

    # coordinates for the blue triangle

    blue_coords = [(0, -100), (-100, -200), (100,-200)]
    

    # drawing the triangles

    triangle(red_coords, "red")

    triangle(green_coords, "green")

    triangle(blue_coords, "blue")

    turtle.done()

 

 

main()
