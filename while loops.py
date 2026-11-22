# My Chore Checklist Countdown

# PART 1: Set today's total number of chores (no list needed)
total_chores = 4
original_count = total_chores
print("You have", original_count, "number of chores")
# PART 2: Keep a counter for completed chores and the current chore number
completed_count = 0
chore_number = 1
# PART 3: Repeat while there are still chores left to check off
while chore_number <= total_chores:
    if chore_number == 1:
        next_chore = "Make ur bed"
    elif chore_number == 2:
        next_chore = "Feed the pet"
    elif chore_number == 3:
        next_chore = "Take out the trash"
    else:
        next_chore = "Wash the dishes"
# PART 5: Only move on to the next chore once it is marked done
    answer = input("Have you finished the chore?(Yes/No: ")
    if answer == "Yes":
      completed_count += 1
      chore_number += 1
      print("Great job chore completed")
    else:
        print("Okay, finish it and check again")

# PART 6: Print how many chores remain after each check
    print("chores remaining", total_chores - completed_count)
    print()
# PART 7: This only prints once every chore is marked done
print("All chores complete")
print("Great job u have completed your enitre checklist today")
# PART 8: A safe look at what an infinite loop would look like
print("Now lets safely peek into an infinite loop")
# PART 9: Print the final chore checklist summary
test_Value = 0
safety_counter = 0
while test_Value <= 0:
    print("This condition never change so this will run forever")
    safety_counter += 1
    if safety_counter == 3:
        print("Stopping here on purpose - A real infinite loop never stops on its own")
        break

print("Total chores assigned today", original_count)
print("chores completed ", completed_count)
print("Chores remianing", total_chores - completed_count)