import time
import random

from constants import PAUSE_TIME
from fighter import Fighter
from data import fighters
from art import logo


def main():

    intro()

    fighter_one = fighters[int(input("Choose the first fighter: "))]
    fighter_two = fighters[int(input("Choose the second fighter: "))]

    print("\n" * 2)

    fight(fighter_one, fighter_two)


def fight(f1: "Fighter", f2: "Fighter") -> None:

    line()
    print(f"{f1.name} will fight {f2.name}!!")
    line()
    print("\n")

    pause()

    if f1.name == f2.name:
        line()
        print("Mirror match! It's a tie!!")
        line()
        return

    line()
    f1.get_info()
    line()
    print("\n")

    pause()

    line()
    f2.get_info()
    line()
    print("\n")

    pause()

    line()
    if f1.power > f2.power:
        print(f"{f1.name} wins!")
    elif f1.power < f2.power:
        print(f"{f2.name} wins!")
    else:
        print("it's a tie!")
    line()
    print("\n")

def pause() -> None:
    time.sleep(PAUSE_TIME)

def line() -> None:
    print("-----------------------------------")

def intro() -> None:
    print("\n" * 2)
    print("##########" * 15)
    print("\n")
    print("welcome to...")
    print(logo)
    print("##########" * 15)
    print("\n" * 2)
    print("Choose a number between 0 and 99 for each fighter")


if __name__ == "__main__":
    main()
