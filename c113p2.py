import random
while True:
    user = (input("enter rock, paper or scissors"))
    list1 = ["rock","paper","scissors"]
    computer = random.choice(list1)
    if user == computer:
        print("tie")
    elif user == "rock":
        if computer=="paper":
            print("computer did",computer,"and computer wins")
        else:
            print("user wins")
            print("computer did", computer)
    elif user == "paper":
        if computer=="scissors":
              print("computer did",computer,"and computer wins")
        else:
             print("user wins")
             print("computer did", computer)
    elif user == "scissors":
        if computer=="rock":
              print("computer did",computer,"and computer wins")
        else:
            print("user wins")
            print("computer did", computer)
    hi = input("do you want to play again? y/n")
    if hi !="y":
        break

