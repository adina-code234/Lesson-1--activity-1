# 1) Import the `random` module to let the computer make a random choice.
import random
# 2) Start an infinite loop using `while True` so the game can repeat for multiple rounds.
while True:

# 3) Take the user's choice as input and store it in `user_action`.
#    (Expected inputs: "rock", "paper", or "scissors".)
    user_action = input("Enter a choice (Rock, Paper, Scissors): ")
# 4) Create a list `possible_actions` containing the three valid moves.
    possible_actions = ["Rock", "Paper", "Scissors"]
# 5) Use `random.choice(possible_actions)` to randomly select the computer’s move
#    and store it in `computer_action`.
    computer_action = random.choice(possible_actions)
# 6) Display both choices (user and computer) using an f-string.
    print("You choose: ", user_action, "Computer choose: ", computer_action)
# 7) Compare `user_action` and `computer_action` to decide the result:
#    a) If both are the same, print that it’s a tie.
#    b) Else if the user chose "rock":
#       i) If computer chose "scissors", user wins.
#       ii) Otherwise, user loses (computer chose "paper").
#    c) Else if the user chose "paper":
#       i) If computer chose "rock", user wins.
#       ii) Otherwise, user loses (computer chose "scissors").
#    d) Else if the user chose "scissors":
#       i) If computer chose "paper", user wins.
#       ii) Otherwise, user loses (computer chose "rock").
    if user_action == computer_action:
        print("Both players selected: ", user_action, "Its a Tie")
    elif user_action == "Rock":
       if computer_action == "Scissors":
          print("Rock smashes scissors u win!!")
       else:
          print("Paper covers rock u loose")
    elif user_action == "Paper":
       if computer_action == "Rock":
          print("Paper covers rock u win!!")
       else:
          print("Scissor cuts paper u losoe")
    elif user_action == "Scissors":
       if computer_action == "Paper":
          print("Scissors cuts Paper u win!!")
       else:
          print("Rock smashes Scissors u losoe")
    play_again = input("Play again(Y/N): ")
    if play_again != "Y":
        break
# 8) After showing the result, ask the user if they want to play again
#    and store the input in `play_again`.

# 9) If `play_again` is not "y", stop the game using `break`.
#    Otherwise, the loop continues and a new round starts.