"""
1) Add the activity details.
   a) Mention the activity name as "Snack Vending Machine".
   b) Introduce the program as a vending machine that accepts coins and gives change.
"""
print ("Activity: Snack Vending Machine")
print ("This program simulates a vending machine that accepts coins and gives change.")
"""

2) Create the change function.
   a) Define `calculate_change(paid, price)`.
   b) Subtract the snack price from the amount paid.
   c) Return the change value.
"""
def calculate_change(paid, price):
    change = paid - price 
    return change
"""

3) Set the snack price and greet the customer.
   a) Store the snack price in `snack_price`.
   b) Print the vending machine heading.
   c) Show the snack cost and accepted coin values.
"""
snack_price = 25
print("=======SNACK VENDING MACHINE=======")
print("This snack costs: ", snack_price, " Units" )
print("Accepted coins are 1,5,10,25")

"""

4) Create tracking variables.
   a) Use `total_inserted` to track the total money inserted.
   b) Use `coins_inserted` to count how many coins were added.
"""
total_inserted = 0
coins_inserted = 0

"""
5) Keep accepting coins.
   a) Use `while True` to keep the coin loop running.
   b) Ask the user to insert a coin.
   c) Convert the input into an integer.
"""
while True:
    coin = int(input("Insert a coin 1,5,10 or 25: "))
    if(coin != 1 and coin != 5 and coin != 10 and coin != 25):
      print("Invalid coin try again!")
      continue
    total_inserted += coin
    coins_inserted += 1
    print("Total coins inserted: ", total_inserted)
    if total_inserted >= snack_price:
       print("enough money inserted")
       break
"""
6) Validate the coin.
   a) Check if the coin is not 1, 5, 10, or 25.
   b) Print an invalid coin message.
   c) Use `continue` to ask for another coin.
"""
"""

7) Add valid coins.
   a) Add the coin to `total_inserted`.
   b) Increase `coins_inserted` by 1.
   c) Print the inserted coin and running total.
"""        
"""

8) Stop when enough money is inserted.
   a) Check if `total_inserted` is greater than or equal to `snack_price`.
   b) Print that enough money was inserted.
   c) Use `break` to stop the loop.

9) Calculate and give change.
   a) Call `calculate_change()` to find the change due.
   b) Print that the snack is being dispensed.
   c) Use `pass` when no change is needed.
   d) Print the change amount when extra money was inserted.

"""
change_due = calculate_change(total_inserted, snack_price)
print("dispensing your snack")
if change_due == 0:
   pass
else:
   print("Here is your change: ", change_due, "units")
"""

10) Print the purchase summary.
   a) Show the snack price.
   b) Show coins inserted and total paid.
   c) Show the change given.
   d) Print a thank you message to end the program.
"""
print("=====PURCHASE SUMMARY=====")
print("Snack price: ", snack_price)
print("Coins inserted: ", coins_inserted)
print("Total paid: ", total_inserted)
print("Change given: ", change_due)
print("===========================")

print("Thanks for your purchase")