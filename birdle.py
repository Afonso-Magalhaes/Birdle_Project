# BIRDLE
# Made by GooberDev

import random

WORD_LEN : int = 5
TIMES : int = 6

GREEN : str = "✅"
YELLOW : str = "⚠️"
GREY : str = "🟥️"

with open("wordle_words.txt") as f:
    WORDS: list[str] = (f.readlines())

class Start:
    @staticmethod
    def title() -> None:
        print("")
        print("====================================")
        print("               BIRDLE               ")
        print("  <ALWAYS PRESS ENTER AFTER INPUT>  ")
        print("====================================")


    @staticmethod
    def choice() -> bool:
        print("")
        print("> Input W to continue")
        print("> Input anything else to quit")
        choice : str = str(input("Enter your choice here: "))

        if choice in ["W", "w"]:
            return True

        return False

    @staticmethod
    def main_menu() -> None:
        Start.title()
        start_game = Start.choice()

        if start_game:
            Game.gameplay_loop()
        else:
            return

class Game:
    @staticmethod
    def choose_word() -> str:
        word_u : str = random.choice(WORDS)
        word : str = ""

        for i in range(WORD_LEN):
            word += word_u[i]

        return word

    @staticmethod
    def print_board(board : list[str], evaluations) -> None:
        print("")
        for i in board:
            word = i.upper()
            row = ""

            for k in range(WORD_LEN):
                row += f"[{word[k]}] "

            print(row, evaluations[board.index(i)])

        for i in range(TIMES - len(board)):
            print("[ ] [ ] [ ] [ ] [ ] ")

        print("(> Input Q to quit)")

    @staticmethod
    def evaluate(word : str, actual_word : str) -> str:
        evaluation : str = ""

        word = word.lower()
        awl: list[str] = []
        # wl : list[str] = []

        for i in range(WORD_LEN):
            awl.append(actual_word[i])
            # wl.append(word[i])

        for i in range(WORD_LEN):
            if not (word[i] in awl):
                evaluation += GREY
            elif word[i] == awl[i]:
                evaluation += GREEN
                awl[i] = ""
            else:
                evaluation += YELLOW
                awl[awl.index(word[i])] = ""

        return evaluation


    @staticmethod
    def gameplay_loop() -> None:
        actual_word : str = Game.choose_word()
        words_inputted : list[str] = []
        evaluations : list[str] = []
        won : bool = False

        for i in range(TIMES):
            Game.print_board(words_inputted, evaluations)
            print("")
            inp_word : str = str(input("Input a word here: "))

            if inp_word in ["Q", "q"]:
                return

            while not ((inp_word.lower() + "\n") in WORDS):
                print("")
                print("That word isn't valid.")
                inp_word = str(input("Input a word here: "))

            evaluations.append(Game.evaluate(inp_word, actual_word))
            words_inputted.append(inp_word)

            if evaluations[i] == f"{GREEN}{GREEN}{GREEN}{GREEN}{GREEN}":
                Game.print_board(words_inputted, evaluations)
                print("")
                print("You won!")
                won = True
                break

        if not won:
            Game.print_board(words_inputted, evaluations)
            print("")
            print("You lost!")
            print(f"The word was {actual_word}")

        print("")
        print("> Input M to return to the main menu")
        print("> Input W to play again")
        print("> Input anything else to quit")
        choice = str(input("Enter your choice here: "))
        if choice in ["M", "m"]:
            Start.main_menu()
        elif choice in ["W", "w"]:
            Game.gameplay_loop()
        else:
            return

Start.main_menu()

class BankAccount:
    def __init__(self, name, money, credits) -> None:
        self.name = name
        self.money = money
        self.credits = credits

afonsos_bank_account = BankAccount("Afonso", 1000, 30)