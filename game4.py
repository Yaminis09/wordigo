'''
game2.py script implementation -
Updated the following logic change.

1. organised the code in function and added main function
for execution of the script.
2. Added the function to check the following -
    1. Lenght of the guess word.
    2. Prevent invalid guesses from consuming attempts.
    Meaning - no invalid guess looses a chance to guess the real word.

game3.py script implementation

1. handle Handle repeated letters correctly
    handling that the yellow's are not repeated if the letter in the guess word
    is repeated but in correct word is not repeated.

game4.py implementation
1. changing the BG_GREEN, BG_YELLOW, BG_RED to green, yellow and red reespectively
because browser cannot read the code

2. delete everything below return result
That means play_wordle(), main(), and the main() call at the very bottom.
Also delete check_input() above colours().
Why: the app imports game.py, which runs the file from top to bottom.

A leftover main() call would start the console game and wait for input()
inside your web page. The app has its own form and doesn't need these.
'''

#import os
import random

words = [
    # ---- Easy (60) ----
    'party', 'smile', 'happy', 'dance', 'music', 'sweet', 'light', 'laugh',
    'jolly', 'cheer', 'treat', 'snowy', 'night', 'candy', 'clock', 'sunny',
    'santa', 'holly', 'elves', 'carol', 'angel', 'cocoa', 'scarf', 'white',
    'bells', 'sugar', 'apple', 'magic', 'photo', 'games', 'movie', 'pasta',
    'pizza', 'bread', 'cream', 'honey', 'grape', 'glass', 'snack', 'toast',
    'frost', 'flame', 'shine', 'merry', 'stars', 'gifts', 'dream', 'peace',
    'lucky', 'fresh', 'relax', 'beach', 'first', 'clean', 'proud', 'great',
    'grand', 'ready', 'super', 'thank', 'trees', 'cards', 'boxes', 'wraps',
     'igloo', 'skate', 'flake', 'glory',
    'young', 'goals', 'hopes', 'sheep', 'newly',

    # ---- Moderate (75) ----
    'feast', 'chime', 'gleam', 'spark', 'blaze', 'torch', 'flute', 'piano',
    'chord', 'disco', 'crowd', 'flash', 'waltz', 'punch', 'baker', 'berry',
    'renew', 'fudge', 'glaze', 'begin', 'start', 'reset', 'ahead', 'grace',
    'unity', 'trust', 'bliss', 'clink', 'comet', 'lunar', 'cloud', 'charm',
    'bloom', 'bravo', 'chill', 'polar', 'debut', 'sleet', 'choir', 'heart',
    'pride', 'royal', 'crown', 'queen', 'fairy', 'story', 'stage', 'jelly',
    'syrup', 'pecan', 'mocha', 'salad', 'glove', 'quilt', 'pearl', 'jewel',
    'satin', 'shiny', 'burst', 'flare', 'fizzy', 'count', 'tempo', 'gnome',
    'icing', 'brave', 'enjoy', 'balmy', 'decor', 'windy', 'jazzy', 'ivory',
    'amber', 'crisp', 'glide','cedar', 'pines', 'glows', 'crepe', 'torte', 'brisk', 'slush', 'skier',
    'camel', 'kings', 'faith', 'novel', 'yearn', 'vigil', 'fairs', 'fling',

    # ---- Difficult (15) ----
    'elate', 'revel', 'mirth', 'aglow', 'ember', 'glint', 'sheen', 'glitz',
    'caper', 'zesty', 'plush', 'vivid', 'amity', 'exult', 'epoch','myrrh', 'spree', 'beano', 'fests',
]
assert all(len(w) == 5 for w in words), "A word is not 5 letters"

assert len(set(words)) == len(words), "A word is repeated"
# Colour code
BG_GREEN = '\u001b[32m'
BG_YELLOW = '\u001b[33m'
BG_RED = '\u001b[31m'
BG_RESET = '\u001b[0m'

# correct word
#correct_word = random.choice(words)
correct_word = random.choice(words).upper()
correct_word = correct_word.upper()
'''
# Check the length of the guess word
def check_input():
    while True:
        guess_word = input('enter guess...').upper().strip()
        if len(guess_word) == 5 and guess_word .isalpha():
            break
        else:
            print(f"Invalid guess. Enter 5 letter word.")
    return guess_word
'''

# Handling colours

def colours(guess_word, correct_word ):
    # 1. build the counts dictionary for correct
    correct_word_dict = {}
    for i in correct_word:
        if i in correct_word_dict:
            correct_word_dict[i] = correct_word_dict[i] + 1
        else:
            correct_word_dict[i] = 1

    
    
    # 2. result = [None] * 5
    result = [None] *5
    
    # 3. pass 1: greens - Check the letter in correct word
    for j in range(5):
        if guess_word[j] == correct_word[j]:
            result[j] = "green"
            correct_word_dict[guess_word[j]] -=  1
 
    # 4. pass 2: yellows - check the letter in the dict for remaining letter

    for j in range(5):
        if result[j] is None: # Check only the None location in the result
            if correct_word_dict.get(guess_word[j],0)>0: # COALSCE concept of sql = .get()
                result[j] = "yellow"
                correct_word_dict[guess_word[j]] -=  1
            else :
                result[j] = "red"            
    return result 





''''
# Main game loop - playing for 5 times only
def play_wordle():
    for _ in range(5):
        
        correct_guess_word = check_input()
        result = colours(correct_guess_word, correct_word )
        

        for guess, correct in zip(correct_guess_word, result):
            print(f"{correct}{guess}{BG_RESET}", end=" ")
        print()
        if correct_guess_word == correct_word:
            print("Tada, you guessed it.")
            return 

        
    print(f"Sorry, you will get it next time.")
    print(f"Correct word was {correct_word}")
    print()

def main():
    # guess_word = check_input()
    # colours(guess_word, correct_word )
    # Execute main game logic
    play_wordle()
    
main()

'''


