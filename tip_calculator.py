"""
Tip Calculator
Author: Atif
Level: Beginner
Description:
This program calculates how much each person should pay
after adding a selected tip percentage to the total bill.
"""

print("Welcome to the tip calculator!")

# Taking user inputs
bill = float(input("What was the total bill? $\n"))
tip = int(input("What percentage tip would you like to give? 10 12 15 \n"))
people = int(input("How many people to split the bill? \n"))

# Calculations
final_tip = bill * (tip / 100)
final_bill = bill + final_tip
split = final_bill / people
final_amount = round(split, 2)

# Output result
print(f"Each person should pay: ${final_amount}")