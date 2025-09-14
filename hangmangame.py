import random

words = ['apple', 'robot', 'cloud', 'space', 'music']
secret_word = random.choice(words)
guessed_letters = []
max_attempts = 6
wrong_guesses = 0
display_word = ['_' for _ in secret_word]

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")

while wrong_guesses < max_attempts and '_' in display_word:
    print("\nWord:", ' '.join(display_word))
    print("Wrong guesses left:", max_attempts - wrong_guesses)
    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabetic character.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try again.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        print("Wrong guess!")
        wrong_guesses += 1

if '_' not in display_word:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nGame over! The word was:", secret_word)
