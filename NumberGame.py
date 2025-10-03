import random

print("Welcome to number guessing game.\n")

low = int(input("Please enter the lowest number in your desired range:"))
high = int(input("Please enter the highest number in your desired range:"))

print(f"I've picked a number for you to guess between {low} and {high}.\n")

right_number = random.randint(low,high)

score = 1

guessed_number = int(input("Guess a number:"))

while guessed_number != right_number:

    print("\nYour guess is not correct.\nGive it another shot.")

    if (guessed_number < low) or (guessed_number > high):
        print("Invalid guess. Please enter a number between 1 and 5.\n")
    elif guessed_number > right_number:
        print("Choose a lower number.\n")
    else:
        print("Choose a higher number.\n")

    score+=1
    guessed_number = int(input("Enter guess number again:"))

print("\nCorrect guess.\n")
print(f"Your final score is: {score} \nThe lower the better!\n")
print("You won. Thank you for playing.")
