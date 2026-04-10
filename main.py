import random, string
from words import words
from visual import lives_visual

def get_word(words):
    correct_word = random.choice(words)
    while "-" in correct_word or " " in correct_word:
        correct_word = random.choice(words)

    return correct_word.upper()


def hangman():
    print(r"""
| |
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _' | '_ \ / _' | '_ ' _ \ / _' | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |
                   |___/
""")
    correct_word = get_word(words)
    letters_word = set(correct_word)
    alphabet = set(string.ascii_uppercase)
    guessed_letters = set()
    correct_letters = set()
    incorrect_letters = set()
    message = ''

    lives = 7
    
    while lives > 0 and len(letters_word) > 0:
        print("\nIncorrect letters: ", ' '.join(sorted(incorrect_letters)))
        print("Correct letters: ", ' '.join(sorted(correct_letters)))
        printed_list = [i if i in guessed_letters else '_' for i in correct_word]
        print(lives_visual[lives])
        print(f"***************{lives}/7 lives left***************")
        print("Current word: ", ' '.join(printed_list))
        
        if message:
            print(message)
            message = ""

        guess = input("Guess a letter: ").upper()

        if guess in guessed_letters:
            message = "You already guessed that letter."
            continue
        
        if len(guess) != 1 or guess not in alphabet:
            message = "Please enter a single valid letter."
            continue
     
        
        if guess in alphabet - guessed_letters:
            guessed_letters.add(guess)
            if guess in letters_word:
                letters_word.remove(guess)
                correct_letters.add(guess)
            else:
                incorrect_letters.add(guess)
                lives -= 1
    if lives > 0:
        print("****************YOU WIN****************")
        print(f"You won!, you correctly guessed {correct_word}")
    else:
        print(lives_visual[lives])
        print("****************YOU LOST****************")
        print("You ran out of lives! :(")
        print(f"The correct word was {correct_word}")

while True:
    hangman()
    again = input("Play again? (Y/N): ").lower()
    if again != 'y':
        break