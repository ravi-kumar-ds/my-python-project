import random

print("Hello 👋 user you play fun game which name is snake, water, and gun 🔥")
print("In this game you want to choose three options (Snake🐍, Water💧, Gun🔫)")

# Use Dictionary for full names.
choices = {
    's': "Snake 🐍",
    'w': "Water 💧",
    'g': "Gun 🔫"
}

# User input
u = input("Enter option (s for snake, g for gun, w for water) : ")
user = u.lower()

# Computer choice
option = ['s', 'w', 'g']
computer = random.choice(option)

# Print Choices.
if user in choices:
    print(f"Your choice is {choices[user]}")
    print(f"Computer choice is {choices[computer]}")
else:
    print("Invalid input ❌")
    exit()

# Game logic
if user == computer:
    print("Result : Draw! 🤝")

elif (user == 's' and computer == 'w') or \
     (user == 'w' and computer == 'g') or \
     (user == 'g' and computer == 's'):
    print("Result : You win! 🎉")

else:
    print("Result : You lose! 😢")
