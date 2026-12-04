import random

choices = ["rock", "paper", "scissors"]
while True:
   user_choice = input("Choose rock, paper, scissors or exit: ").lower()
   if user_choice == "exit":
     print("Thanks for playing")
     break

   if user_choice not in choices:
     print("Invalid choice!")
   else:
      computer_choice = random.choice(choices) 
      print("You chose:", user_choice)
      print("Computer chose:", computer_choice)
      winning_moves = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
      }

      if user_choice == computer_choice:
        print("It is a tie")
      elif winning_moves[user_choice] == computer_choice:
        print("You win")
      else:
        print("Computer wins")

      
