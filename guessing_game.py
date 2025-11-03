import random

easy_words = ["cat", "dog", "fish", "bird", "rabbit", "hamster", "parrot", "turtle", "snake", "lizard"]
medium_words = ["elephant", "giraffe", "monkey", "kangaroo", "penguin", "dolphin", "whale", "crocodile", "tiger", "zebra"]
hard_words = ["butterfly", "octopus", "squirrel", "rhinoceros", "hippopotamus", "gorilla", "leopard", "cheetah", "panda", "koala"]

print("Welcome to the Word Guessing Game!")
print("Choose a difficulty level: easy, medium, or difficult")

level = input("Enter the difficulty level: ").lower()

if level == "easy":
    secret = random.choice(easy_words)

elif level == "medium":
    secret = random.choice(medium_words)

elif level == "hard":
    secret = random.choice(hard_words)

else:
    print("Invalid choice. Defaulting to easy level.")
    secret = random.choice(easy_words)


attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Enter your guess: ").lower() 
    attempts += 1

    if guess == secret:  
       print("Congratulations! You guessed the word in", attempts, "attempts.")
       break

    hint = ""
    for i in range(len(secret)):
        if i<len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"

    print("Hint:", hint)

print("Thanks for playing!")


     