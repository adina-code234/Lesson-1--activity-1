
# PART 1: Ask for today's temperature
temperature = int(input("What is the temperature today?"))
# PART 2: Decide between a jacket and a t-shirt
if temperature < 30:
   outift = "jacket"
   print("It is cold today, wear a", outift)
else:
   outfit = "tshirt"
   print("It is hot today, wear a", outfit)
# PART 3: Ask whether it is raining
raining = input("Is it raining? yes/no")
# PART 4: Add an umbrella reminder only if it is raining
if raining == "yes":
   print("Please take an umbrella")
# PART 5: Ask for the wind speed
windspeed = int(input("What is the windspeed"))
# PART 6: Decide whether a windbreaker is needed
if windspeed > 30:
   windbreaker = "Yes"
   print("it is windy, we need a windbreaker on ur", outift)
else:
   windbreaker = "No"
   print("It is not windy, no need of windbreaker on ur", outift)
# PART 7: Ask whether there are puddles on the ground
puddles = input("Are there any puddles on the ground?")
# PART 8: Decide between boots and sneakers
if puddles == "yes":
   shoes = "boots"
   print("the ground is wet, please wear", shoes)
else:
   shoes = "sneakers"
   print("The ground is not wet, wear", shoes)
# PART 9: This message always prints, no matter what was chosen above
print("The weather check has been completed")
# PART 10: Print the final outfit summary
print("The temperature is", temperature)
print("Outfit chosen", outfit)
print("Rain present", raining)
print("Windbreaker needed?", windbreaker)
print("shoes chosen", shoes)