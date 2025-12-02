# this program takes 2 lenghts and widths, to calculate the area and compares to see which is greater

length_A = float(input("Enter length A: "))
width_A = float(input("Enter width A: "))

length_B = float(input("Enter length B: "))
width_B = float(input("Enter width B: "))

# used the walrus operator and f string all together 
print(f"Area A: {(area_A := length_A * width_A):.2f}")

print(f"Area B: {(area_B := length_B * width_B):.2f}")

if (area_B > area_A):
    print("Area B is greater than Area A")
else:
    print("Area A is greater than Area B")

    
