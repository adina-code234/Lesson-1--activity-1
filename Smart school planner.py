# Smart School Day Planner
print("===Smart school day planner===")
print("Answer three quick questions and i will plan your day \n")
day = input("What day is it? (Monday - Sunday)").strip().capitalize()
weather = input("What is the weather (sunny/rainy/cloudy)").strip().lower()
homework = input("Is your homework done? (Yes/No)").strip().lower()
print()
print("===Your plan for {day} ===")

# Topic 1 -- if-elif-else: classify the day
if day in ("Saturday" , "Sunday"):
   print("The day type is a weekend enjoy your day")
elif day == "Monday":
   print("Return the calculator")
elif day == "Tuesday":
   print("Exam day")
elif day in ("Wednesday", "Thursday", "Friday"):
   print("Lock in for next exam")
else:
   print("Day not recognized please check the statement")
# Topic 2 -- AND operator: sunny AND homework done
if weather == "sunny" and homework == "Yes":
   print("You can go to the park and play")
# Topic 3 -- OR operator: rainy OR cloudy
if weather == "rainy" or weather == "cloudy":
   print("Please take an umbrella it might rain")
# Topic 4 -- NOT operator: homework NOT done
if not homework == "yes": 
   print("Stay at home and complete the homework")
# Topic 5 -- Combining AND + OR + NOT together
if weather == "sunny" and homework != "yes":
   print("Stay at home and do the homework before going out")
elif day in ("saturday", "sunday") and weather == "sunny":
   print("Perfect day to go out and play")
else:
   print("please enter the correct day")
print()
print("Plan completed have a wonderful day")