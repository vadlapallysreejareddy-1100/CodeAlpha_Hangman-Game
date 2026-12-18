import random
import hangman_stages 
word_list=["apple","beautiful","potato"]
lives=6
chosen_word=random.choice(word_list)
print(chosen_word)
display=[]
for i in range(len(chosen_word)): #0 1 2 3 4 5 #apple 
    display.append('_')
print(display)
game_over=False
while not game_over:
    guessed_letter=input("Guess a letter: ").lower() #x _ _ _ _ _
    for position in range(len(chosen_word)):#0 1 2 3 4
        letter = chosen_word[position]
        if letter==guessed_letter: #p == x
            display[position] = guessed_letter

    print(display)
    if guessed_letter not in chosen_word:
        lives -= 1
        print("wrong guess!")
        print("Lives left:",lives)
        if lives == 0:
            game_over = True
            print("You lose!!")
            print("The word was:",chosen_word)
    if '_' not in display:
        game_over=True
        print("You win !!")
    print(hangman_stages.stages[lives])