from fighter import Fighter

def main():

    fighter_one = Fighter("luffy", 9)
    fighter_two = Fighter("spongebob", 4)

    fight(fighter_one, fighter_two)


def fight(f1: "Fighter", f2: "Fighter") -> None:
    print(f"{f1.name} fights {f2.name}")


if __name__ == "__main__":
    main()
