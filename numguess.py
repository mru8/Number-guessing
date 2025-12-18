import random

min_num = int(input("Enter minimum value:"))
max_num = int(input("Enter maximum value:"))

ran_num = random.randint(min_num, max_num)

user_num = int(input("Guess the number:"))

if user_num > ran_num:
    print("Too High")
elif user_num < ran_num:
    print("Too low")
else:
    print("Hooray!! Correct Guess.")

