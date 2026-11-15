"""
1) Add the activity details.
   a) Mention the activity name as "Custom Ride Builder".
   b) Mention the file name as `ride_builder.py`.
   c) Mention the lesson as "Nested Conditional Statements".
"""
print("========================")
print("Welcome to Ride Builder")
print("========================")
print()
"""
2) Display the welcome message.
   a) Print a title banner for the ride builder.
   b) Add blank lines to keep the output neat.

3) Show the first vehicle choices.
   a) Display Bike as option 1.
   b) Display Car as option 2.
   c) Ask the user to enter 1 or 2.
"""
print("Step 1: pick your vehicle: ")
print("1 - Bike")
print("2 - Car")
print()
choice = input("Enter 1 or 2:")
print()
"""
4) Check the main choice.
   a) Use `if` when the user chooses Bike.
   b) Use `elif` when the user chooses Car.
   c) Use `else` for an invalid choice.
"""
if choice == "1":
   print("Step 2: pick your bike type")
   print("1- scooty")
   print("2- Mountain bike")
   print()
   bike_type = input("Enter your 1 or 2")
   print()
   if(bike_type == "1"):
      print("You picked scooty")
      print("Top speed is 80km/hr")
      print("Best for city roads")
   else:
      print("You picked mountain bike")
      print("Top speed is 40km/hr")
      print("Best for offroad trails")
elif choice == "2":
   print("Step 2: Pick your car type")
   print("1 - sedan")
   print("2 - SUV")
   print()
   car_type = input("Enter 1 or 2")
   print()
   if (car_type == "1"):
      print("You picked sedan")
      print("Seats are for 5 passengers")
      print("Best for family trips")
   else:
      print("You picked SUV")
      print("Seats are for 7 passengers")
      print("Suv is best for offroad adventures")
else:
   print("Not a valid choice")
   print("Please enter 1 for Bike or 2 for Car")
print()

print("==========================")
print("Your custom ride is ready")
print("Enjoy the journey")
print("==========================")
"""

5) Use nested conditions for Bike.
   a) Show bike type options only if the user picked Bike.
   b) Ask the user to choose Scooty or Mountain Bike.
   c) Use an inner `if-else` to display the selected bike details.
"""

"""

6) Use nested conditions for Car.
   a) Show car type options only if the user picked Car.
   b) Ask the user to choose Sedan or SUV.
   c) Use an inner `if-else` to display the selected car details.

7) Display ride details.
   a) Print the selected ride name.
   b) Print speed or seat information.
   c) Print what the ride is best used for.

8) Handle invalid input.
   a) Show an error message if the first choice is not 1 or 2.
   b) Ask the user to enter the correct option next time.

9) End the program.
   a) Print a closing banner.
   b) Display a message saying the custom ride is ready.
"""