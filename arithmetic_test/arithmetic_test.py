import random

operations = ['+', '-', '*']

def get_level():
    while True:
        print("Which level do you want? Enter a number:")
        print("1 - simple operations with numbers 2-9")
        print("2 - integral squares of 11-29")
        try:
            level = int(input("> "))
            if level in [1, 2]:
                return level
        except ValueError:
            pass
        print("Incorrect format.")

def generate_task(level):
    if level == 1:
        a = random.randint(2, 9)
        b = random.randint(2, 9)
        op = random.choice(operations)
        if op == '+':
            correct = a + b
        elif op == '-':
            correct = a - b
        else:
            correct = a * b
        return f"{a} {op} {b}", correct
    else:
        a = random.randint(11, 29)
        return f"{a}", a ** 2

level = get_level()
score = 0

for _ in range(5):
    task, correct = generate_task(level)
    print(task)

    while True:
        try:
            answer = int(input("> "))
            break
        except ValueError:
            print("Incorrect format.")

    if answer == correct:
        print("Right!")
        score += 1
    else:
        print("Wrong!")

print(f"Your mark is {score}/5.")

save = input("Would you like to save the result? Enter yes or no.\n> ")
if save.lower() in ["yes", "y"]:
    name = input("What is your name?\n> ")
    level_desc = "simple operations with numbers 2-9" if level == 1 else "integral squares of 11-29"
    with open("results.txt", "a") as f:
        f.write(f"{name}: {score}/5 in level {level} ({level_desc}).\n")
    print('The results are saved in "results.txt".')