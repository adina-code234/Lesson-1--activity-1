# 1) Show a message asking the user to enter marks for 5 subjects.
print("Enter marks for 5 subjects")

# 2) Take 5 separate integer inputs and store them in:
#    `markOne`, `markTwo`, `markThree`, `markFour`, `markFive`.
markOne = int(input())
markTwo = int(input())
markThree = int(input())
markFour = int(input())
markFive = int(input())
# 3) Add all 5 marks and store the total in `tot`.
tot = markOne + markTwo + markThree + markFour + markFive
# 4) Divide `tot` by 5 to calculate the average and store it in `avg`.
avg = tot / 5
# 5) Use if–elif–else to decide the grade based on `avg`:
#    - If avg is between 91 and 100 (inclusive) → print Grade A1
#    - Else if avg is between 81 and less than 91 → print Grade A2
#    - Else if avg is between 71 and less than 81 → print Grade B1
#    - Else if avg is between 61 and less than 71 → print Grade B2
#    - Else if avg is between 51 and less than 61 → print Grade C1
#    - Else if avg is between 41 and less than 51 → print Grade C2
#    - Else if avg is between 33 and less than 41 → print Grade D
#    - Else if avg is between 21 and less than 33 → print Grade E1
#    - Else if avg is between 0 and less than 21 → print Grade E2
#    - Else → print "Invalid Input!"
validRange = range(0,101)
if (avg not in validRange):
   print("Invalid input")
elif(avg in range(91, 100)):
   print("Grade A1")
elif(avg in range(81, 91)):
   print("Grade A2")
elif(avg in range(71, 81)):
   print("Grade B1")
elif(avg in range(61, 71)):
   print("Grade B2")
elif(avg in range(51, 61)):
   print("Grade C1")
elif(avg in range(41, 51)):
   print("Grade C2")
elif(avg in range(33, 41)):
   print("Grade D")
elif(avg in range(21, 33)):
   print("Grade E1")
elif(avg in range(0, 21)):
   print("Grade F")