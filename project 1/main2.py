import random

computer = random.choice([1,-1,0])
youstr = input("Enter your choice: ")
youdict = {"s": 1, "g" : 0, "w": -1}
reversedict = {1 : "Snake", 0 : "Gun", -1 : "Water"}

you = youdict[youstr]

print(f"You chose {reversedict[you]}\n And computer chose {reversedict[computer]}")

if(computer == you ):
    print("It's a Draw")

else :
    if((computer-you==-2) and (computer-you==1)):
        print("You Win")
    else :    
        print('You Lose')