import random

# List of predefined words
words = ["python", "computer", "program", "developer", "keyboard"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
attempts = 0

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

# Create blanks for the word
display_word = ["_"] * len(word)

while attempts < max_attempts and "_" in display_word:

    print("\nWord:", " ".join(display_word))
    print("Incorrect guesses remaining:", max_attempts - attempts)

    guess = input("Guess a letter: ").lower()

    # Check if input is a single letter
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check whether the letter is in the word
    if guess in word:
        print("Correct guess!")

        # Reveal the correct letter
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        attempts += 1
        print("Wrong guess!")

# Game result
if "_" not in display_word:
    print("\n================================")
    print("Congratulations! You won!")
    print("The word was:", word)
    print("================================")

else:
    print("\n================================")
    print("Game Over!")
    print("The word was:", word)
    print("================================")