#Square root
square = float(input("Enter a number: \n"))
root = float(0)

if square < 0:
    print("Negative numbers don't have square roots")
else:
    root = square ** 0.5
    print("The root of ", square ," is: ", root)
