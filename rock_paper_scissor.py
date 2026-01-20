print("=================== \
Rock Paper Scissors \
=================== \
 \
1) ✊ \
2) ✋ \
3) ✌️")

x = "✊"
y = "✋"
z = "✌️"

user_input = int(input("Choose your weapon (1-3): "))

import random
computer_input = random.randint(1,3)

if user_input or computer_input == 1:
    user_input = x
    computer_input = x

elif user_input or computer_input == 2:
    user_input = y
    computer_input = y
else:
    user_input = z
    computer_input = z

print("You chose:", user_input)
print("Computer chose:", computer_input)

if user_input == computer_input:
    print("It's a tie!")

elif (user_input == 1 and computer_input == 3) or \
     (user_input == 2 and computer_input == 1) or \
     (user_input == 3 and computer_input == 2):
    print("You win!")
else:
    print("Computer wins!")

