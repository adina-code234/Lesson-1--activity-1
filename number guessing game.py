secret = 27 
lives = 5

print("Number guessing game")
print("Guess a number between 1 and 50")

while lives >= 1:
    guess = int(input("Enter your guess: "))


    if guess == secret:
        print("Your guess is right!!")
        print("the secret number is", secret)
        break
    else:
        lives = lives - 1
        print("Lives left", lives)
if lives == 0:
    print("Sorry u lost the guessing limit")
    print("Secret number was", secret)

