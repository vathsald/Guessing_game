import random


def play_game():
    levels = {
        1: ("Easy", 15, 50),
        2: ("Medium", 10, 75),
        3: ("Hard", 5, 100),
    }

    print("\nChoose a difficulty level:")
    for number, (name, chances, limit) in levels.items():
        print(f"{number}. {name}: number from 1 to {limit}, {chances} attempts")

    while True:
        try:
            level = int(input("Enter the level number: "))
        except ValueError:
            level = None

        if level in levels:
            break
        print("Invalid level, enter 1, 2 or 3")

    name, chances, limit = levels[level]
    num = random.randint(1, limit)
    attempt = 0

    print(f"\n{name} level: guess a number from 1 to {limit}")
    print(f"You get {chances} attempts. Good luck :)")

    while chances > 0:
        print("\nAttempts left:", chances)

        try:
            guess = int(input(f"Enter your guess (1-{limit}): "))
        except ValueError:
            print("Invalid guess, enter a whole number")
            continue

        if guess < 1 or guess > limit:
            print(f"Out of range, enter a number from 1 to {limit}")
            continue

        attempt += 1
        chances -= 1

        if guess > num:
            print("Too high! Try lower")
        elif guess < num:
            print("Too low! Try higher")
        else:
            print("Correct!")
            print("Number of attempts:", attempt)
            print("Your score:", chances + 1)
            break
    else:
        print("Game over, the correct number was", num)


play_game()

while True:
    decision = input("\nDo you want to play again? (y/n): ").strip().lower()
    if decision == "y":
        play_game()
    elif decision == "n":
        print("Thank you for playing")
        break
    else:
        print("Invalid choice, enter y or n")
