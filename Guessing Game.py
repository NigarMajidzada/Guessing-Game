import random

name = input("What is your name? ")

print("Good Luck ! ", name)

words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']

word = random.choice(words)

print("Guess the characters")

guesses = ''
turns = len(word)


while turns > 0:

    failed = 0

    for char in word:

        if char in guesses:
            print(char, end="")

        else:
            print("_",end='')
            failed += 1

    if failed == 0:
        print()
        print("You Win")
        print("The word is: ", word)
        break

    print()

    guess = input("guess a character:")

    len_guess= len(word)-len(guess)

    if  guess.isalpha() and len(guess)==1  :
        guesses += guess

        if guess not in word:

            turns -= 1
            print("Wrong")
            print("You have", + turns, 'more guesses')

            if turns == 0:
                print("You Loose")
    else:
        raise TypeError("Wrong input")







