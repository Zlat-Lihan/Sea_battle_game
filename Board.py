from Ship import Ship

class Board:

    def __init__(self, player_board):
        self.player_board = player_board #чья доска
        self.ships_on_board = [] #список кораблей
        self.cages_with_shots = [] #список ходов

    def __iter__(self): #передаем итерируемый объект (список всех кораблей)
        return iter(self.ships_on_board)

    def get_player_board(self):
        return self.player_board

    def get_ships_on_board(self): #передаем список кораблей
        return self.ships_on_board

    def get_cages_with_shots(self): #передаем список ходов
        return self.cages_with_shots

    def removing_all_shots(self): #удаляем все ходы
        self.cages_with_shots = []

    def shot(self, coordinates): #добавляем очередной ход
        self.cages_with_shots.append(coordinates)

    def board_output(self): #вывод доски на экран
        print(f"Доска с кораблями {self.player_board}") #заголовочные строки
        print("     1  2  3  4  5  6") #заголовочные строки
        print("   ------------------") #заголовочные строки
        for vert in range(6): #перечисляем вертикальный параметр
            if vert == 0:
                vert = "А" #вертикальны параметр обзываем буквой соответствующей
            elif vert == 1:
                vert = "Б"
            elif vert == 2:
                vert = "В"
            elif vert == 3:
                vert = "Г"
            elif vert == 4:
                vert = "Д"
            elif vert == 5:
                vert = "Е"
            print(vert, end=' | ') #печатаем вертикальный параметр и разделитель
            for goriz in range(6): #перечисляем горизональную составляющую доски
                flag = 0 #флаг для определения вывода чего-либо помимо пустой клетки
                for ship in self.get_ships_on_board(): #перебираем все корабли
                    if ship.get_direction() == 'г' and vert == ship.get_coordinate()[0]: #корабль размещен или горизонтально или вертикально и проверка на вертикальную координату
                        if str(ship.get_coordinate()[1]) <= str(goriz + 1) < str(int(ship.get_coordinate()[1]) + ship.get_ship_length()): #проверяем что координата,которую сейчас перечисляем принадлежит кораблю из списка
                            if (vert + str(goriz + 1) in self.cages_with_shots): #проверяем что координата,которую сейчас перечисляем принадлежит списку ходов
                                print(' X ', end='') #если принадлежит и ходу и кораблю, то "Х"
                                flag = 1
                            else: #если нет такого хода, то
                                if self.player_board == "компьютер": #не показываем корабль, если это доска компьютера
                                    print(" О ", end='')
                                else:
                                    print(f' {chr(9632)} ', end='') #показываем корабль, если это доска игрока
                                flag = 1
                    elif ship.get_direction() == 'в' and str(goriz + 1) == ship.get_coordinate()[1]: #корабль размещен или горизонтально или вертикально и проверка на гориз координату
                        if ship.get_coordinate()[0] <= vert < chr(ord(ship.get_coordinate()[0]) + ship.get_ship_length()): #так же как выше, только для вертикального размещения
                            if (vert + str(goriz + 1) in self.cages_with_shots):
                                print(' X ', end='')
                                flag = 1
                            else:
                                if self.player_board == "компьютер":
                                    print(" О ", end='')
                                else:
                                    print(f' {chr(9632)} ', end='')
                                flag = 1
                if flag == 0 and (vert + str(goriz + 1) in self.cages_with_shots): #если не заполнили клетку (flag == 0) и есть такой выстрел
                    print(' Т ', end='') #то промах
                    flag = 1
                if flag == 0: #если не заполнили клетку (flag == 0) ничем до этого
                    print(" О ", end='') #то пустая клетка
            print()

    def add_ships_on_board(self, ship): #добавление корабля на доску
        self.ships_on_board.append(ship)

    def removing_all_ships(self): #удаление всех кораблей с доски
        self.ships_on_board = []

