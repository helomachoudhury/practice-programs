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