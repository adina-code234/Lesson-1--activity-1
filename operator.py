"""
1) Add the activity details.
   a) Mention the activity name as "Farm Harvest Calculator".
   b) Introduce the program as a harvest and earnings calculator.
"""
print("Farm harvest calculator")
print("This is a program to show the harvest and calculate the earnings")
"""
2) Store harvest values.
   a) Use the assignment operator `=` to store harvest from five fields.
   b) Store each field's harvest in separate variables.
"""
field1 = 10
field2 = 20
field3 = 30
field4 = 40
field5 = 50

"""

3) Use arithmetic operators.
   a) Use `+` to calculate the total harvest.
   b) Use `/` to calculate the average harvest per field.
   c) Use `*` to calculate total earnings.
"""
total = field1 + field2 + field3 + field4 + field5
average = total / 5
price_per_kg = 15
total_earnings = total * price_per_kg
"""
4) Display total, average, and earnings.
   a) Print the total harvest in kilograms.
   b) Print the average harvest per field.
   c) Print the total earnings in rupees.
"""
print("Total harvest= ",total , "kg")
print("The average is= ",average , "kg")
print("Total earning= rs ",total_earnings)
"""

5) Use floor division and modulus.
   a) Use `//` to calculate the number of full 25 kg bags.
   b) Use `%` to calculate the leftover grain.
   c) Print the full bags and leftover amount.
"""
bag = total // 25
leftover_grain = total % 25
print("Full bag=",bag)
print("leftover grain=",leftover_grain)
"""

6) Use comparison operators.
   a) Compare this year's harvest with last year's harvest.
   b) Use `>` to check if this year is better.
   c) Use `==` to check if both years are the same.
   d) Use `>=` to check if this year is at least as good.
"""
last_year = 500
print("Better than last year?",total > last_year)
print("Same as last year?", total == last_year)
print("Atleast as good?", total >= last_year)
"""

7) Use assignment operators.
   a) Use `+=` to add bonus crop to the total.
   b) Use `-=` to subtract grain saved as seeds.
   c) Print the updated harvest after each change.
"""
total += 30
print("total after bonus crop=", total)
total -= 15
print("total after grains saved as seeds=", total)

"""

8) Calculate the final bag count.
   a) Use floor division again after adjustments.
   b) Print the final number of bags packed.
"""
final_bag_count = total // 25
print("final bag count= ", final_bag_count)