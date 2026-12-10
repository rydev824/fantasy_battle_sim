def main():

    fighters = [
        ("luffy", 9),
        ("spongebob", 3)
    ]

    fight(fighters[0], fighters[1])

def fight(f1: tuple, f2: tuple) -> None:
    print(f"{f1[0]} fights {f2[0]}")


if __name__ == "__main__":
    main()
