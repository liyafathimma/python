import random

choices = ['stone', 'paper', 'scissors']

userChoice = input("choose your choice: ")
computerChoice = random.choice(choices)

print("you chose :", userChoice)
print("computer chose :", computerChoice)

if userChoice == computerChoice:
    print(" its a draw")
elif userChoice=="stone" and computerChoice=="scissors":
    print("you win")
elif userChoice=="scissors" and computerChoice=="paper":
    print("you win")
elif userChoice=="paper" and computerChoice=="stone":
    print("you win")
else:
    print("computer wins")
