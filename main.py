import time
import random

from constants import PAUSE_TIME
from fighter import Fighter


def main():

    fighters = [Fighter("luffy", 9), Fighter("spongebob", 4)]
    fighter_one = random.choice(fighters)
    fighter_two = random.choice(fighters)

    fight(fighter_one, fighter_two)


def fight(f1: "Fighter", f2: "Fighter") -> None:

    line()
    print(f"{f1.name} will fight {f2.name}!!")
    line()

    pause()

    if f1.name == f2.name:
        line()
        print("Mirror match! It's a tie!!")
        line()
        return

    line()
    f1.get_info()
    line()

    pause()

    line()
    f2.get_info()
    line()

    pause()

    line()
    if f1.power > f2.power:
        print(f"{f1.name} wins!")
    elif f1.power < f2.power:
        print(f"{f2.name} wins!")
    else:
        print("it's a tie!")
    line()

def pause() -> None:
    time.sleep(PAUSE_TIME)

def line() -> None:
    print("------------------------------")


if __name__ == "__main__":
    main()
