# 1) Store values in `v`, `w`, `x`, `y`, and `z`.
v = 3
w = 5
x = 7
y = 8
z = 0
# 2) Calculate the expression (v + w) * x / y and store the result back in `z`.
z = (v + w) * x / y
# 3) Print the value of `z` with a message.
print("Value of (v + w) * x / y = ", z)
# 4) Store a name in `name` and a number in `age`.
name = "Adina"
age = 0
# 5) Check this condition using `or` and `and`:
#    - The code checks if `name` is "Alex"
#      OR (if `name` is "John" AND `age` is 2 or more).
#    - If the condition is true, print the welcome message.
#    - Otherwise, print the goodbye message.
if name == "Adina" or name == "jhon" and age >= 2:
   print("Hello welcome")
else:
   print("Goodbye")