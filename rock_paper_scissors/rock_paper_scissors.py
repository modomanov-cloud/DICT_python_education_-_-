import random

name = input("Enter your name: > ")
print(f"Hello, {name}")

score = 0
try:
    with open("rating.txt", "r") as f:
        for line in f:
            parts = line.strip().split()
            if parts[0] == name:
                score = int(parts[1])
                break
except FileNotFoundError:
    pass

user_options = input("> ")
if user_options == "":
    options = ['rock', 'paper', 'scissors']
else:
    options = user_options.split(',')

print("Okay, let's start")

def get_result(user, computer, options):
    if user == computer:
        return 'draw'
    idx = options.index(user)
    n = len(options)
    others = options[idx+1:] + options[:idx]
    half = n // 2
    if computer in others[:half]:
        return 'lose'
    else:
        return 'win'

while True:
    user = input("> ")

    if user == '!exit':
        print("Bye!")
        break
    elif user == '!rating':
        print(f"Your rating: {score}")
    elif user not in options:
        print("Invalid input")
    else:
        computer = random.choice(options)
        result = get_result(user, computer, options)
        if result == 'draw':
            print(f"There is a draw ({computer})")
            score += 50
        elif result == 'lose':
            print(f"Sorry, but the computer chose {computer}")
        else:
            print(f"Well done. The computer chose {computer} and failed")
            score += 100