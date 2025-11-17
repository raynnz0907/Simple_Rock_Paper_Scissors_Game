import random

user_wins = 0
computer_wins = 0
options = ["rock","paper","scissors"]

while True:
    user_input = input("Enter your choice, Rock/Paper/Scissors or Q to quit: ").lower()
    if user_input == "q":
        break 
    if user_input not in options:
        continue
    random_number = random.randint(0,2)
    computer_choice = options[random_number] #1.rock #2.paper #3.scissors
    
    if user_input == "scissors" and computer_choice == "rock":
        print("You lost!, computer got a point")
        computer_wins += 1
        

    elif user_input == "paper" and computer_choice == "scissors":
        print("You lost!, computer got a point")
        computer_wins += 1 

    elif user_input == "rock" and computer_choice == "paper":
        print("You lost!, computer got a point")
        computer_wins += 1

    else:
        print("You won")
        user_wins += 1 


if computer_wins > user_wins:
    print("You lost")

if computer_wins == user_wins:
    print(f"Both of you got {user_wins} {computer_wins}, so its a tie.")

else:
    print("Congrats you won")

print("Goodbye!")
print(f"You got {user_wins} points")
print(f"The computer got {computer_wins} points")