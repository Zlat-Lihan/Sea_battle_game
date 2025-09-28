import re

from Ship import Ship

def checking_and_entering_yes_and_no(message): #проверка ввода на 'Y' или 'N'
    while True:
        try:
            user_s_choice = input(message)
            if user_s_choice != "N" and user_s_choice != "Y" and user_s_choice != "n" and user_s_choice != "y":
                raise ValueError('Неверный ввод. Введите "Y" или "N"')
            user_s_choice = user_s_choice.upper()
            return user_s_choice
        except ValueError as e:
            print(e)


def end_of_game_check(board): #проверяем на конец игры
    for ship in board.get_ships_on_board(): #берем все коробли с доски
        if ship.get_ship_life_status() != "dead": #проверяем статусы всех кораблей. Если есть отличный статус от "dead", то возвращаем True
            return True
    print(f"Все корабли {board.get_player_board()} потоплены") #если все статусы "dead", то выводим сообщение и заканчиваем игру, возвращая False
    return False

def checking_placement_ships(ship, board): #проверка кораблей на близость друг к другу
    for ship_from_board in board: # в классе доски реализован супер метод __iter__. Получаем все корабли с доски
        if not(ship == ship_from_board): #реализовано супер метод __eq__ (равенство). Проверяем на близость. Корабли не равны, когда их нельзя разместить, т.е. расстояние между ними слишком маленькое
            return False
    return True

def checking_correctness_entering_ship_coordinates(ship, board, num_cells): #проверяем корректность координат для ручного ввода (т.е. только для игрока)
    letters = ['А', 'Б', 'В', 'Г', 'Д', 'Е']
    numbers = ['1', '2', '3', '4', '5', '6']
    coord = list(ship.split()) #берем отдельно координаты
    if re.match(r'[А-Е,а-е][1-6]\s+[в,г,В,Г]', ship): #проверка на нужный формат ввода
        coord[0] = coord[0].upper()  # добавляем регистронезависимость
        coord[1] = coord[1].lower()  # добавляем регистронезависимость
    if re.match(r'[А-Е,а-е][1-6]\s+[в,г,В,Г]', ship) and len(coord) == 2 and (coord[1] == "г" or coord[1] == "в") and coord[0][0] in letters and coord[0][1] in numbers: #проверяем на корректность
        if checking_placement_ships(Ship(coord[0][0], coord[0][1], num_cells, coord[1]), board): #проверка кораблей на близость друг к другу
            if coord[1] == "г" and str(int(coord[0][1]) + (num_cells - 1)) in numbers: #проверка на нахождение всего корабля в игровом поле
                return True #если все проверки прошли верно
            elif coord[1] == "в" and (chr(ord(coord[0][0]) + (num_cells - 1))) in letters: #проверка на нахождение всего корабля в игровом поле
                return True #если все проверки прошли верно
            else: #если проверка на нахождение всего корабля в игровом поле не прошла
                print("Корабль выходит за пределы игрового поля. Попробуйте еще раз.")
                return False
        else: #если проверка кораблей на близость друг к другу не прошла
            print("Корабль находится слишком близко к другим кораблям. Попробуйте еще раз.")
            return False
    else: #если проверка на корректность не прошла
        print("Формат ввода неверный. Попробуйте еще раз. Смотрите пример.")
        return False

def checking_correctness_entering_ship_coordinates_for_automatically(ship, board, num_cells): #проверяем корректность координат для автоматической генерации
    letters = ['А', 'Б', 'В', 'Г', 'Д', 'Е']
    numbers = ['1', '2', '3', '4', '5', '6']
    coord = ship[0] #отдельно берем координаты
    if checking_placement_ships(Ship(coord[0], coord[1], num_cells, ship[1]), board): #проверка кораблей на близость друг к другу
        if ship[1] == "г" and str(int(coord[1]) + (num_cells - 1)) in numbers: #проверка на нахождение всего корабля в игровом поле
            return True
        elif ship[1] == "в" and (chr(ord(coord[0]) + (num_cells - 1))) in letters: #проверка на нахождение всего корабля в игровом поле
            return True
        else:
            return False
    else:
        return False



def checking_the_status_of_ships(board, shot): #проверка и обновление статуса кораблей
    for ship in board.get_ships_on_board(): #берем по порядку все корабли
        if shot in ship.get_ship_cells(): #сравниваем координату выстрела с координатами клеток корабля
            if ship.get_ship_length() == 1: #если попали в одноклеточный
                ship.set_ship_life_status("dead") #то сразу меняем статус на убит
                board.board_output() #выводим доску
            elif ship.get_ship_length() == 2 and ship.get_ship_life_status() == "alive": #если двухклеточный и был жив(не попали ни разу по нему)
                ship.set_ship_life_status("wounded") #становится ранен
                board.board_output()
            elif ship.get_ship_length() == 2 and ship.get_ship_life_status() == "wounded": #если двухклеточный и был ранен (попали один раз)
                ship.set_ship_life_status("dead") #становится убит
                board.board_output()
            elif ship.get_ship_length() == 3 and ship.get_ship_life_status() == "alive": #если трехклеточный и был жив
                ship.set_ship_life_status("wounded") #становится ранен
                board.board_output()
            elif ship.get_ship_length() == 3 and ship.get_ship_life_status() == "wounded": #если трехклеточны и был ранен
                flag = 0
                for cell in ship.get_ship_cells(): #проверяем все клетки корабля, чтобы понять, ранен был один раз или несколько
                    if cell in board.get_cages_with_shots():
                        flag += 1
                if flag == 3: #если флаг равен 3, значит поразили 3 клетки корабля и он убит. если 1 или 2, то ничего не меняем, т.к. статус ранен уже стоит(условие ранее)
                    ship.set_ship_life_status("dead") #меняем статус на убит.
                board.board_output()
            return True
    else:
        return False
