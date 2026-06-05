''' 
-1 = water
1 = snake
0 = gun
'''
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
    if(computer == 1 and you == 0):        # comp - you = 1
        print("You Win")

    elif(computer==1 and you==-1):       # comp-you = 2
        print("You lose")
    
    elif(computer==0 and you == 1):       # comp-you = -1
        print("You lose")
    elif(computer==0 and you==-1):       # comp-you = 1
        print("You Win")
    elif(computer==-1 and you==1):         # c-y = -2
        print("You Win")       
    elif(computer==-1 and you == 0):       # -1
        print("You lose")
    else:
        print("Something went wrong")

        