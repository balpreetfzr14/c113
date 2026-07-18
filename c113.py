import random
a = random.randint(10,20)
while True:
    guess = int(input("guess a number between 10 and 20"))
    if guess == a:
        print("you guessed it right")
        break
    else:
        print("try again")
