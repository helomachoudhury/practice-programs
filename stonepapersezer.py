# Stone paper sezer

import random
computer = random.choice([-1, 0, 1])
user = int(input("Enter a no: "))
if user <= -2 or user >= 2:
    print("Please enter a value between -1 to 1")
else:
    combination = {0: "Stone", 1: "Paper", -1: "Scissor"}
    user_choice = combination[user]
    print(f"user entered value: {user_choice} \n computer entered value: {combination[computer]}")

    if computer == user:
        print("It's a Draw")
    elif computer == -1 and user == 0:      # -1
        print("Congratulation! You win.")
    elif computer == -1 and user == 1:      # -2
        print("Oh no! You Lose.")
    elif computer == 1 and user == 0:      # 1
        print("Oh no! You Lose.")
    elif computer == 1 and user == -1:      # 2
        print("Congratulation! You win.")
    elif computer == 0 and user == 1:      # -1
        print("Congratulation! You win.")
    elif computer == 0 and user == -1:      # 1
        print("Oh no! You Lose.")

# OR:- 

diff = (computer - user)
    if diff == -1 or diff == 2:
        print("Congratulation! You win.")
    elif diff == 0:
        print("It's a Draw")
    else:
        print("Oh no! You Lose.")
        
# OR:-

import random
computer = random.choice(["Stone","Paper","Sezer"])
mychoice = input("Enter your choice: ")
print(f"Computer is choose:{computer}")
if mychoice == computer:
  print ("It's a Draw")
elif mychoice == "Stone" and computer == "Paper":
    print ("You Loose!")
elif mychoice == "Stone" and computer == "Sezer":
    print ("You Win!")
elif mychoice == "Paper" and computer == "Sezer":
    print ("You Loose!")
elif mychoice == "Paper" and computer == "Stone":
    print ("You Win!")
elif mychoice == "Sezer" and computer == "Paper":
    print ("You Win!")
elif mychoice == "Sezer" and computer == "Stone":
    print ("You Loose!")
else:
    print("Something went wrong!")