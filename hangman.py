import random

def get_word():
    """Return a random word from the predefined list."""
    words = ["python", "computer", "programming", "hangman", "challenge"]
    return random.choice(words)

def display_hangman(tries):
    """Display the hangman ASCII art based on remaining tries."""
    stages = [
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |     
           -
        """,
        """
           --------
           |      |
           |      O
           |    
           |      
           |     
           -
        """,
        """
           --------
           |      |
           |      
           |    
           |      
           |     
           -
        """
    ]
    return stages[tries]

def play_hangman():
    """Main function to play the hangman game."""
    print("Welcome to Hangman Game!")
    print("Guess the word one letter at a time. You have 6 incorrect guesses.")
    
    word = get_word()
    word_letters = set(word)
    guessed_letters = set()
    tries = 6
    
    while len(word_letters) > 0 and tries > 0:
        print(display_hangman(tries))
        print(f"Tries remaining: {tries}")
        
        # Display current progress
        word_list = [letter if letter in guessed_letters else '_' for letter in word]
        print("Current word: " + " ".join(word_list))
        
        # Get user input
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
            
        guessed_letters.add(guess)
        
        if guess in word_letters:
            word_letters.remove(guess)
            print("Good guess!")
        else:
            tries -= 1
            print("Wrong guess!")
    
    if tries == 0:
        print(display_hangman(tries))
        print(f"Game Over! The word was: {word}")
    else:
        print(f"Congratulations! You guessed the word: {word}")

if __name__ == "__main__":
    play_hangman()
