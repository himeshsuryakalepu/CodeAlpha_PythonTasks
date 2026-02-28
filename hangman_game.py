import random
import string
def hangman():
    words = ['kangaroo','purple','guava','badminton','aravind']
    clues = ['The word is a animal','The word is a colour','The word is a Fruit','The word is a physical games','The word is a Name']
    life = 6
    p = []
    print("WELCOME TO HANGMAN GAME\n")
    print("Guess the word with help of the clue and win the game, you can make atomost 6 mistakes only you can guess only one letter at a time")
    print("\n Clue : ",end="")
    gen = random.randint(0,4)
    word = words[gen]
    print(clues[gen])
    l = len(words[gen])
    ans = ['_']*l
    print(*ans)
    print("\nIf your guess was correct the blank will be filled for your entered letter")
    while life!=0:
            user = input("\nEnter the letter from A to Z : ")
            u = user.lower()
            if len(u)>1 or not u.isalpha():
                print("Please enter valid input\n")
                continue
            else:
                p.append(u)
                found = False
                for j in range(len(word)):
                    if u == word[j]:
                        ans[j] = u
                        found = True
                if '_' not in ans :
                    print(*ans)
                    print("\nCongratulations! Your Guess was correct!")
                    print("You Won the Game!\n")
                    break
                if found:
                    print(*ans)
                    print("\nStill know entered Letters are :",end=" ")
                    print(*p)
                elif found == False:
                    life = life -1
                    if life == 5:
                            print(f"\nYou lose a life still you have {life} attempts\n")
                            print("--+-------+--  ")
                            print("  |       |")
                            print("  |       O")
                            print("  |      ")
                            print("  |      ")
                            print("  |")
                            print("  |")
                            print("  |")
                            print("--^--")
                            print("\nStill know entered Letters are :",end=" ")
                            print(*p)
                    elif life == 4:
                            print(f"\nYou lose a life still you have {life} attempts\n")
                            print("--+-------+--  ")
                            print("  |       |")
                            print("  |       O")
                            print("  |       |")
                            print("  |      ")
                            print("  |")
                            print("  |")
                            print("  |")
                            print("--^--")
                            print("\nStill know entered Letters are :",end=" ")
                            print(*p)
                    elif life == 3:
                            print(f"\nYou lose a life still you have {life} attempts\n")
                            print("--+-------+--  ")
                            print("  |       |")
                            print("  |       O")
                            print("  |      /|")
                            print("  |      ")
                            print("  |")
                            print("  |")
                            print("  |")
                            print("--^--")
                            print("\nStill know entered Letters are :",end=" ")
                            print(*p)
                             
                    elif life == 2:
                            print(f"\nYou lose a life still you have {life} attempts\n")
                            print("--+-------+--  ")
                            print("  |       |")
                            print("  |       O")
                            print("  |      /|\\")
                            print("  |      ")
                            print("  |")
                            print("  |")
                            print("  |")
                            print("--^--")
                            print("\nStill know entered Letters are :",end=" ")
                            print(*p)
                             
                    elif life == 1:
                            print(f"\nYou lose a life still you have {life} attempts\n")
                            print("--+-------+--  ")
                            print("  |       |")
                            print("  |       O")
                            print("  |      /|\\")
                            print("  |      / ")
                            print("  |")
                            print("  |")
                            print("  |")
                            print("--^--")
                            print("\nStill know entered Letters are :",end=" ")
                            print(*p)
                             
                    elif life == 0:
                            print("--+-------+--  ")
                            print("  |       |")
                            print("  |       O")
                            print("  |      /|\\")
                            print("  |      / \\")
                            print("  |")
                            print("  |")
                            print("  |")
                            print("--^--")
                            print("\nStill know entered Letters are :",end=" ")
                            print(*p)
                            print("\nThe man is completely hanged You Lose the Game")
                            print("Game over\nBetter Luck Next Time\n")
                                                              
hangman()
while(True):
    print("Do u want to play again then press :Y (or) press : N to quit")
    print()
    i = input("Enter u r opinion here :")
    j = i.lower()
    if len(i)>1 or not i.isalpha() or (j != 'y' and j != 'n'):
        print("Please enter valid input(Y or N)")
    elif j == 'y':
        hangman()
    elif j == 'n':
        print("Thanks for playing Hangman Game we expect you enjoyed a lot")
        break
    
        
    
    
    
    


