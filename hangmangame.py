import random
print("====>gusse name of fruits<====")
# List of words for the game
words = ['apple', 'banana', 'orange', 'mango', 'grape', 'blueberry', 'papaya']

# Randomly choose a word from the list
secret_word = random.choice(words)
# To store correct and incorrect guessed letters
correct_letters = []
wrong_letters = []
# Total allowed attempts (wrong guesses)
attempts = 6

# Main game loop: continue until no attempts remain
while attempts > 0:
    # Display the current state of the guessed word
    current_display = ''
    for letter in secret_word:
        if letter in correct_letters:
            current_display += letter + ' '
        else:
            current_display += '_ '
    print("\nWord:", current_display.strip())
    
    # Display wrong guesses and attempts remaining
    if wrong_letters:
        print("Wrong guesses:", ' '.join(wrong_letters))
    print("Attempts remaining:", attempts)
    
    # Get a letter guess from the player
    guess = input("Guess a letter: ").lower()
    # Validate input: it should be a single alphabetic character
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabetical letter.")
        continue
    # Check if letter was already guessed
    if guess in correct_letters or guess in wrong_letters:
        print("You already guessed that letter. Try again.")
        continue
    
    # Check if guess is in the secret word
    if guess in secret_word:
        print("Good guess!", guess, "is in the word.")
        correct_letters.append(guess)
    else:
        print("Sorry,", guess, "is not in the word.")
        wrong_letters.append(guess)
        attempts -= 1
    
    # Check if player has guessed all letters (win condition)
    if all(letter in correct_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word:", secret_word)
        break

# If loop exits without a win, the player has run out of attempts
if attempts == 0:
    print("\nGame over! The word was:", secret_word)
