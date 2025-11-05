
import random

def choose_word():
    words = ["apple", "banana", "orange", "grape", "watermelon", "pineapple", "strawberry", "kiwi"]
    return random.choice(words)

def display_word(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"
    return display

def hangman():
    word = choose_word()
    guessed_letters = []
    attempts = 6

    print("Welcome to Hangman!")
    print("Guess the word: ", display_word(word, guessed_letters))

    while True:
        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts -= 1
            print("Incorrect guess! You have {} attempts left.".format(attempts))
            if attempts == 0:
                print("Sorry, you ran out of attempts. The word was '{}'.".format(word))
                break
        else:
            print("Correct guess!")

        display = display_word(word, guessed_letters)
        print(display)

        if "_" not in display:
            print("Congratulations! You guessed the word '{}'!".format(word))
            break

if __name__ == "__main__":
    hangman()
