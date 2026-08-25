
import random


def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "tie"

    if (
        (player_choice == "rock" and computer_choice == "scissors")
        or (player_choice == "scissors" and computer_choice == "paper")
        or (player_choice == "paper" and computer_choice == "rock")
    ):
        return "player"

    return "computer"


def play_round():
    choices = ["rock", "paper", "scissors"]

    player_choice = input("Choose rock, paper, or scissors: ")
    computer_choice = random.choice(choices)

    print(f"You chose: {player_choice}")
    print(f"Computer chose: {computer_choice}")

    return determine_winner(player_choice, computer_choice)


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
    print("If there is a tie, you will play again until someone wins.")
    print()

    round_number = 1

    while True:
        print(f"--- Round {round_number} ---")
        result = play_round()

        if result == "tie":
            print("It's a tie! Rematch!")
            print()
            round_number += 1
        elif result == "player":
            print("You win!")
            break
        else:
            print("Computer wins!")
            break


if __name__ == "__main__":
    main()



