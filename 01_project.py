#                       PROJECT 1: SNAKE, WATER, GUN GAME                                    

import random

#..............................Instructions............................
print("Hello👋 user you play fun game which name is snake, water, and gun 🔥")
print("In this game you want to chose three options(Snake🐍, Water💧, Gun🔫)")

#.............................user input...............................

u = input("Enter option(s for snake, g for gun, w for water) :")
user = u.lower()   # for convert upper latter into lower
print(f"Your choice is {user}")


#...........................computer input...............................

option = ['s', 'w', 'g']
computer = random.choice(option)  #computer randomly chose option from option list
print(f"Computer choice is {computer}")


#............conditional expression for win, lose, and draw................

if user == computer:
        print("Result : Draw! 🤝")

elif (user == 's' and computer == 'w'):
        print("Result : You win! 🎉")
elif(user == 'w' and computer == 'g'):
        print("Result : You win! 🎉")
elif(user == 'g' and computer == 's'):
        print("Result : You win! 🎉")

elif user in option:
        print("Result : You lose! 😢")

else:

        print("Invalid input ❌")
