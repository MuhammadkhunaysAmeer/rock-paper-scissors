import random
options = ["rock", "paper", "scissor"]
user_choice = input("enetr your choice")
computer_choice = random.choice(options)
if user_choice == computer_choice:
    print("tie")
elif user_choice == "rock" and computer_choice == "scissors":
    print("win")
elif user_choice == "paper"and computer_choice == "rock":
    print("win")
elif user_choice == "scissors" and computer_choice == "paper":
    print("win")
else:
    print("lose")         

    