print("--- Triangle Pattern Printer ---")
height=int(input('Enter the desired height of the triangle: '))
print("Height of the triangle: {}".format(height))
for i in range(height):
    for star_count in range(i+1):
        print("*", end="")
    print()