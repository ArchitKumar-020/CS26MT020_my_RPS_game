import random 
def main(): 
    print("Welcome to Rock Paper Scissors!") 
    print() 
    print("Rules:") 
    print("Two players secretly choose rock, paper, or scissors.") 
    print("Rock beats scissors.") 
    print("Scissors beats paper.") 
    print("Paper beats rock.") 
    print("If both players choose the same option, it is a tie.") 
    print() 
    choices = ["rock", "paper", "scissors"] 
    player_choice = input("Choose rock, paper, or scissors: ")
    computer_choice = random.choice(choices)
    print(f"You chose: {player_choice}") 
    print(f"Computer chose: {computer_choice}") 
if __name__ == "__main__": main()
