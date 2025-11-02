import random

print("|🎲 Welcome In Guessing Number Game !! |\n\n")


guessed = random.randint(1, 10)
attmpt = 0

while True:

    num = float(input("Please guesse number from 1 to 10: "))
    attmpt += 1

    if num > guessed:
        print("\n⬆️  Too High ! Try Again.")
    elif num < guessed:
        print("\n⬇️  Too Low ! Try Again.")
    elif num == guessed:
        print("\n🎉 Correct ! you guessed the number in", attmpt, "tries.")
        break
