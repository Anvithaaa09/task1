import random
 
# Predefined word list (5 words)
WORDS = ["python", "coding", "hangman", "laptop", "science"]
 
def display_state(guessed_letters, word, wrong_guesses):
    # Show the word with blanks
    display = " ".join(letter if letter in guessed_letters else "_" for letter in word)
    print(f"\nWord: {display}")
    print(f"Wrong guesses left: {6 - wrong_guesses}")
    print(f"Letters guessed: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
 
def hangman():
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6
 
    print("=" * 40)
    print("       Welcome to Hangman!")
    print("=" * 40)
    print(f"The word has {len(word)} letters. You have {max_wrong} chances.\n")
 
    while wrong_guesses < max_wrong:
        display_state(guessed_letters, word, wrong_guesses)
 
        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print(f"\n You WIN! The word was: '{word}'")
            break
 
        # Get player input
        guess = input("\nGuess a letter: ").lower().strip()
 
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
 
        if guess in guessed_letters:
            print(f"  You already guessed '{guess}'. Try another.")
            continue
 
        guessed_letters.add(guess)
 
        if guess in word:
            print(f" '{guess}' is in the word!")
        else:
            wrong_guesses += 1
            print(f" '{guess}' is NOT in the word!")
 
    else:
        # Reveal word on loss
        display_state(guessed_letters, word, wrong_guesses)
        print(f"\n Game Over! The word was: '{word}'")
 
    print("\nThanks for playing Hangman!")
 
if __name__ == "__main__":
    hangman()