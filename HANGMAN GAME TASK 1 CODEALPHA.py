import random

# List of predefined words
words = ["apple", "banana", "grape", "orange", "mango"]

# Randomly choose a word
word_to_guess = random.choice(words)
word_length = len(word_to_guess)

# Create a display with underscores
display = ["_"] * word_length

# Set the number of allowed incorrect guesses
max_attempts = 6
attempts_left = max_attempts

# Store letters already guessed
guessed_letters = []

print("Welcome to Hangman!")
print("Guess the word: ", " ".join(display))

while attempts_left > 0 and "_" in display:
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try a different letter.")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        # Reveal the guessed letter in the display
        for index, letter in enumerate(word_to_guess):
            if letter == guess:
                display[index] = guess
        print("Correct!", " ".join(display))
    else:
        attempts_left -= 1
        print(f"Wrong guess! Attempts left: {attempts_left}")
        print(" ".join(display))

# Game result
if "_" not in display:
    printf(f"congratulations! you guessed the word '{word_to_guess}'.")
else:
    printf(f"Game Over! The word was '{word_to_guess}'.")