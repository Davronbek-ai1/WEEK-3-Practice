print("--- Movie Ticket Pricer ---")
age_str=input("Please enter your age: ")
age=int(age_str)
if age <= 12:
    print("You are in 'Children' category")
    print("Your ticket price is: 8$")
elif age <= 64:
    print("You are in 'Adults' category")
    print("Your ticket price is: 15$")
else:
    print("You are in 'Seniors' category")
    print("Your ticket price is: 10$")