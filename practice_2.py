print("--- Running Total Calculator ---")
print("Enter numbers to add them up. Type 'done' to see the total.")
total=0
while True:
    user_input = input("Enter a number or 'done': ")
    if user_input == 'done':
        print("\n--- Final Calculation ---")
        print(f"The final sum of all numbers is: {total}")
        break
    else:
        input_float = float(user_input)
        total = total + input_float
        print(f"Current total: {total}")