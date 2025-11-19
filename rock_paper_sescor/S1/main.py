
import random


"""
===================================

Rock Paper Scisssors game.
object oriented programing.

===================================
"""


class RockPaperScissors():
    """
    main Class
    run project 
    get choices
    see who wins
    show scores
    """

    def __init__(self):
        "player and bot choices"

        self.choices = ["rock" , "paper" , "scissor"]


    def get_player_choice(self) -> str:

        player_choice = input(f"please enter your choice {self.choices}: ").lower()
        if player_choice in self.choices:
            return player_choice
        else:
            print(f"Please enter a valid choice between {self.choices}")
            return self.get_player_choice()


    def get_bot_choice(self):

        return random.choice(self.choices)

    
    def who_wins(self, player_choice: str, bot_choice: str) -> int:
        "if equal return 0, win 1, lose -1"
        if player_choice == bot_choice:
            print(f"Equal! \nYour choice: {player_choice} \nBot choice: {bot_choice}")
            return 0
        elif (player_choice == "rock" and bot_choice == "scissor") or \
            (player_choice == "scissor" and bot_choice == "paper") or \
            (player_choice == "paper" and bot_choice == "rock"):
            print(f"You win! \nYour choice: {player_choice} \nBot choice: {bot_choice}")
            return 1
        else:
            print(f"You lose! \nYour choice: {player_choice} \nBot choice: {bot_choice}")
            return -1


    def play(self, start_score):
        print("-_-_-_-_-_-_-Rock Paper Scissors-_-_-_-_-_-_-")
        score = start_score
        while True:
            player_choice = self.get_player_choice()
            bot_choice = self.get_bot_choice()
            result = self.who_wins(player_choice, bot_choice)
            score += result
            print(f"Current score: {score}")
            
            
            if score == 0 :
                play_again = input("Enter 'q' to quit or any key to continue: ").lower()
                if play_again == "q":
                    print("Thanks for playing!")
                    return
                score = start_score




new_game = RockPaperScissors()
new_game.play(5)
                

            


            
        



