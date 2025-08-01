
'''
1 for rock
0 for paper
-1 for scissor


'''
import random

computer = random.randint(-1,1)

print("🎮 Welcome to Rock-Paper-Scissors Game 🎮")

print("r for rock")
print("p for paper")
print("s for scissor")

youDict = {"r":1, "p":0 , "s":-1}
reveseDict = {1:"rock" , 0:"paper" , -1:"scissor"}

while True:
    ## score tracking
    user_score=0
    computer_score=0

    ## asking how many rounds to play
    round = int(input("Enter how many rounds You want to Play 🎮: "))

    for i in range(1,round+1):

        print(f"🎲 Round: {i} 🎲")
        

        yourstr = input("Enter your choice(r/p/s): ").lower()

        if yourstr not in youDict:
            print("Invalid input!. Pls choose between(r/p/s): ")
        else:
            you = youDict[yourstr]


        print(f"You choose: {reveseDict[you]}")
        print(f"Computer choose: {reveseDict[computer]}")


        if(computer==you): 
            print("It's a Draw!")

        else:
            if(you==1 and computer==0):
                print("Paper covers Rock")
                print("You loose this round:")
                computer_score+=1

            elif(you==1 and computer==-1):
                print("Rock crushes Scissors")
                print("You win this round!")
                user_score+=1

            elif(you==0 and computer==1):
                print("Paper covers Rock")
                print("You win this round!")
                user_score+=1

            elif(you==0 and computer==-1):
                print("Scissors cut Paper")
                print("You loose this round:")
                computer_score+=1

            elif(you==-1 and computer==1):
                print("Rock crushes Scissors")
                print("You loose this round:")
                computer_score+=1

            elif(you==-1 and computer==0):
                print("Scissors cut Paper")
                print("You win this round!")
                user_score+=1

            else:
                print("something went wrong")



    ### final score
    print("Game over! Final Scores.")
    print(f"Your-score: {user_score}")
    print(f"Computer-score: {computer_score}")

    if(user_score>computer_score):
        print("Congratulations! You win this Game.")
    elif(user_score<computer_score):
        print("Sorry! You loose this game,Better luck next time.")
    else:
        print("It's a tie game.")

    play_again= input("Do you want to play again? (y/n): ").lower()

    if (play_again != 'y'):
        print("Thanks for Playing , Goodbye.")
        break

                    

                    
                    