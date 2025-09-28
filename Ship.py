

class Ship:
    def __init__(self, letter_coordinate, digit_coordinate, ship_length, direction):
        self.letter_coordinate = letter_coordinate #буквенная координата
        self.digit_coordinate = digit_coordinate #числовая координата
        self.ship_length = ship_length #длина корабля
        self.direction = direction #направление корабля
        self.ship_life_status = 'alive' #первоначально все корали со статусом alive, по мере попадания по ним: wounded dead
        if self.direction == "г" and self.ship_length == 3: #заполняем в список клетки корабля в зависимости от количества палуб и направления корабля
            self.ship_cells = [self.letter_coordinate + self.digit_coordinate]
            self.ship_cells.append(self.letter_coordinate + str(int(self.digit_coordinate) + 1))
            self.ship_cells.append(self.letter_coordinate + str(int(self.digit_coordinate) + 2))
        elif self.direction == "г" and self.ship_length == 2:
            self.ship_cells = [self.letter_coordinate + self.digit_coordinate]
            self.ship_cells.append(self.letter_coordinate + str(int(self.digit_coordinate) + 1))
        elif self.ship_length == 1:
            self.ship_cells = [self.letter_coordinate + self.digit_coordinate]
        elif self.direction == "в"  and self.ship_length == 3:
            self.ship_cells = [self.letter_coordinate + self.digit_coordinate]
            self.ship_cells.append(chr(ord(self.letter_coordinate) + 1) + self.digit_coordinate)
            self.ship_cells.append(chr(ord(self.letter_coordinate) + 2) + self.digit_coordinate)
        elif self.direction == "в"  and self.ship_length == 2:
            self.ship_cells = [self.letter_coordinate + self.digit_coordinate]
            self.ship_cells.append(chr(ord(self.letter_coordinate) + 1) + self.digit_coordinate)

    def __eq__(self, other): #реализовано равенство, на самом деле это для проверки близости кораблей
        for i in range(self.ship_length): #перечисляем все клетки этого корабля
            for j in range(other.get_ship_length()): #перечисляем все клетки корабля с которым сравниваем
                if self.direction == 'г' and other.get_direction() == "г": #положение кораблей
                    if abs(ord(other.get_coordinate()[0]) - ord(self.letter_coordinate)) <= 1 and abs((int(other.get_coordinate()[1]) + j) - (int(self.get_coordinate()[1]) + i)) <= 1: #если оба коробля горизонтально, то вычитаем буквенную составляющую коорадинаты, как есть, а следующие итерации (длина кораля идет только по цифровой координате) добавляем только к буквенной составляющей координаты
                        return False #если расстояние между соседними координатами (каждой клетки с каждой) меньше 1, т.е. нет пустой клетки, то выводим False, т.е. корабли не равны.
                elif self.direction == 'г' and other.get_direction() == "в": #положение кораблей
                    if abs((ord(other.get_coordinate()[0]) + j) - ord(self.letter_coordinate)) <= 1 and abs(int(other.get_coordinate()[1]) - (int(self.get_coordinate()[1]) + i)) <= 1: #то же, только в случае с вертикальным размещением меняем перебираем клетки буквенной составляющей координаты
                        return False #так же, как выше
                elif self.direction == 'в' and other.get_direction() == "г": #положение кораблей
                    if abs(ord(other.get_coordinate()[0]) - (ord(self.letter_coordinate) + i)) <= 1 and abs((int(other.get_coordinate()[1]) + j) - int(self.get_coordinate()[1])) <= 1:
                        return False
                elif self.direction == 'в' and other.get_direction() == "в": #положение кораблей
                    if abs((ord(other.get_coordinate()[0]) + j) - (ord(self.letter_coordinate) + i)) <= 1 and abs(int(other.get_coordinate()[1]) - int(self.get_coordinate()[1])) <= 1:
                        return False
        return True

    def get_ship_length(self):
        return self.ship_length

    def get_coordinate(self):
        return (self.letter_coordinate, self.digit_coordinate)

    def get_direction(self):
        return self.direction

    def get_ship_life_status(self):
        return self.ship_life_status

    def set_ship_life_status(self, status):
        self.ship_life_status = status

    def get_ship_cells(self): #передаем список клеток корабля
        return self.ship_cells