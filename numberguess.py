import random

choice = input("wanna play(y)or no play(n)")
count = 0

if choice == "y":
    num = random.randint(1,100)

    while True:
        guess = int(input("enter the number to guess"))
        count += 1

        if num < guess:
            print("guess lower")
        elif num > guess:
            print("Guess higher")
        elif num == guess:
            print("You guessed it, GOOD BOYY!!")
            print(f"you guessed it in {count} tries")
            break

else:
    print("thanks for polaying")
    