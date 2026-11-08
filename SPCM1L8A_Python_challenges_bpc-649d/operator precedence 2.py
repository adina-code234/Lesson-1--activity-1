# 1) Ask the user to enter the numerator and store it in `numn`.
print("Enter a numerator")
numn = int(input())
# 2) Ask the user to enter the denominator and store it in `numd`.
print("Enter a denominator")
numd = int(input())
# 3) Check if `numn` is divisible by `numd`:
#    - Find the remainder when `numn` is divided by `numd`.
#    - If the remainder is 0, it means perfectly divisible.
if numn % numd == 0:
   print(str(numn) +" is divisible"+ str(numd))
else:
   print(str(numn) +" is not divisible"+ str(numd))
# 4) If divisible, print that `numn` is divisible by `numd`.

# 5) Otherwise, print that `numn` is not divisible by `numd`.