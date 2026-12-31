from tkinter import *
import random

word_list = [ "python", "dog", "cat", "dolphin", "disert"]

# take a random word and split it into a list 

while True :
    random_word = random.choice(word_list)
    player_list = []
    random_word_list = []
    player_trys = 5
# split the word 
    for x in random_word:
        random_word_list.append(x)
        player_list.append("-")
    print(player_list)

# the logec
    while True:
        print ("".join(player_list))
        print(player_list)
# the lost
        if player_trys == 0:
            print("you lost x_x")
            break
        elif player_list == random_word_list :
            print("you win ^_^")
            break

        player_later = (input("Enter a liter: ")).lower()
        if player_later in player_list :
            print("you all ready have this later")
        # to this "it is add the faking word "
        elif player_later in random_word_list :
                player_list.pop(random_word_list.index(player_later))
                player_list.insert(random_word_list.index(player_later),player_later)
        
        elif player_later not in random_word_list :
            player_trys -=1
            print(f"you have {player_trys}")
        
