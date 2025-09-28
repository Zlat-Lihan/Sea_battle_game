

class PlayerHitRepeatMoveError(Exception): #свой класс исключение, который выводится, когда было попадание
    def __init__(self, message="Игрок попал. Сделайте еще один ход"):
        self.message = message
        super().__init__(self.message)

class EndOfTheGameError(Exception): #свой класс исключение, который выводится при конце игры
    def __init__(self, message="Конец игры."):
        self.message = message
        super().__init__(self.message)

