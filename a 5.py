"""
1) Create a greeting function.
   a) Define `greet_customer()` with no arguments.
   b) Print a welcome message for the lemonade stand.
   c) Call the function to display the greeting.
"""
def greet_customer():
    print ("welcome to the lemonade stand")
    print("Fresh lemonade made just for you")

    greet_customer()
"""
2) Ask for sale details.
   a) Ask for the price per cup.
   b) Convert the price into a float.
   c) Ask for the number of cups sold.
   d) Convert the cups sold into an integer.
"""
price_per_cup = float(input("Enter the price per cup in dollars: "))
cups_sold = int(input("Enter the number of cups sold: "))

"""
3) Create the total cost function.
   a) Define `calculate_total(price, cups)`.
   b) Multiply price by cups to calculate the total.
   c) Return the total value.

"""
def calculate_total(price, cups):
    total = price * cups 
    return total

"""

4) Calculate and display the total cost.
   a) Call `calculate_total()` with the user inputs.
   b) Store the returned value in `total_cost`.
   c) Use `round()` to round the total to 2 decimal places.
   d) Print the rounded total cost.
"""
total_cost = calculate_total(price_per_cup, cups_sold)
rounded_total = round(total_cost, 2)
print ("total_cost = ", rounded_total )

"""

5) Ask for the amount paid.
   a) Ask how much money the customer paid.
   b) Convert the amount into a float.
"""
amount_paid = float(input("Enter the amount paid by the customer: "))
"""

6) Create the change function.
   a) Define `calculate_change(paid, total)`.
   b) Subtract the total cost from the amount paid.
   c) Return the change amount.
"""
def calculate_change():
    change_amount = paid - total_cost
    return change_amount

"""

7) Calculate the change due.
   a) Call `calculate_change()` with the amount paid and total cost.
   b) Store the returned value in `change_due`.
   c) Use `round()` to round the change to 2 decimal places.
"""
change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)
"""

8) Create the thank you message function.
   a) Define `thank_you_message(cups)`.
   b) Use `if` to check if 5 or more cups were sold.
   c) Return a big order message for 5 or more cups.
   d) Return a regular thank you message for fewer cups.

"""
def thank_you_message(cups):
  if cups >= 5:
    return "Wow big order, Thank you so much for your support"
  else:
    return "Thanks for stopping by the stand"

"""

9) Store the closing message.
   a) Call `thank_you_message()` using the cups sold.
   b) Store the returned message in `closing_message`.
"""
closing_message = thank_you_message(cups_sold)

"""

10) Print the final receipt.
   a) Print the lemonade stand receipt heading.
   b) Display price, cups sold, total cost, amount paid, and change due.
   c) Print the closing message.
   d) Print a closing line to complete the receipt.
"""
print(" ")
print("=====LEMONADE STAND RECEIPT=====")
print("Price per cup: ", price_per_cup)
print("Cups sold: ", cups_sold)
print("Total cost: ", rounded_total)
print("Amount paid: ", amount_paid)
print("Change due: ", rounded_change)
print(closing_message)
print("===================================")