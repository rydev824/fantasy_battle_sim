class Fighter:
    def __init__(self, name: str, power: int) -> None:
        self.name: str = name
        self.power: int = power

    def get_info(self) -> None:
        print(f"{self.name} has {self.power} power")
