import os
import platform
import time
from random import randint

from Ship import Ship
from Board import Board
from My_Exception import PlayerHitRepeatMoveError, EndOfTheGameError
from Checks import checking_correctness_entering_ship_coordinates, checking_correctness_entering_ship_coordinates_for_automatically, \
                    checking_the_status_of_ships, end_of_game_check

def clear_console(): #очистка консоли
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

player_s_board = Board("игрок") #создание доски игрок
computer_board = Board("компьютер") #создание доски компьютер
def creating_a_ship(num_cells): #Создаем корабль и проверяем что он точно может быть создан (проверка на близость и корректность)
    while True:
        if num_cells > 1:
            ship = input(
                f"Введите корабль {num_cells} клетки для размещения: 'координаты', 'ориентация(г = горизонтально, в = вертикально)' (прим: А2 г)\n"
                f"Для начала ввода кораблей на доске заново введите 'new': ") #если больше 1 клетки корабль, то вводим еще положение
        else:
            ship = input(
                f"Введите корабль 1 клетки для размещения: 'координаты' (прим: А2)\n"
                f"Для начала ввода кораблей на доске заново введите 'new': ") #если корабль однопалубный, то вводим только клетку
            if ship != "new":
                ship += " г" #добавляем направление, т.к. для создания корабля нужно направление
        if ship == "new":
            return ship
        if checking_correctness_entering_ship_coordinates(ship, player_s_board, num_cells): #проверяем корректность координат
            ship = list(ship.split())
            ship[0] = ship[0].upper()
            ship[1] = ship[1].lower()
            return Ship(ship[0][0], ship[0][1], num_cells, ship[1]) #возвращаем корабль

def ship_generation_automatically(board): #автоматическая генерация, выбираем на какую доску
    letters = ['А', 'Б', 'В', 'Г', 'Д', 'Е']
    numbers = ['1', '2', '3', '4', '5', '6']
    direction = ['в', 'г']
    Number_of_ships = 7 #сколько кораблей нужно создать
    while Number_of_ships > 0: #цикл чтобы перезапустить генерацию, если невозможно создать корабли (слишком долго создаются)
        Number_of_ships = 7 #обновляем количество кораблей которые нужно создать, если генерация зашла в тупик и перезапускаем ее
        generation_time_start = time.time() #отметка по времени начала генерации
        board.removing_all_ships() #удаляем все ранее сгенерированные корабли
        board.removing_all_shots() #очищаем все ходы, если игру запускаем повторно
        while Number_of_ships > 0: #цикл создания кораблей
            coordinates = [letters[randint(0, 5)], numbers[randint(0, 5)]] #рандомим клектку для носа корабля
            chosen_direction = direction[randint(0, 1)] #рандомим направление
            selected_length = 0
            if Number_of_ships == 7: #вначале ставим 3х палубник
                selected_length = 3
            elif 5 <= Number_of_ships <= 6: #потом ставим два 2х палубника
                selected_length = 2
            else:
                selected_length = 1 #потом ставим однопалубники
            ship = [coordinates[0] + coordinates[1], chosen_direction] #создаем список с данными корабля
            if checking_correctness_entering_ship_coordinates_for_automatically(ship, board, selected_length): #проверяем корректность координат
                Number_of_ships -= 1 #если все хорошо с проверкой корабля, то будем его добавлять и значит уменьшаем количество кораблей, которые нужно добавить
                board.add_ships_on_board(Ship(coordinates[0], coordinates[1], selected_length, chosen_direction)) #добавляем корабль на доску
            generation_time_finish = time.time() #отметка временная вторая
            generation_time = generation_time_finish - generation_time_start #засекаем скольк уже создаем корабли
            if generation_time > 0.05: #если сликом долго (намного дольше, чем обычно), то значит последний корабль разместить невозможно и нужно перезапустить генерацию заново
                break
    board.board_output() #выводим доску после генерации

def creating_ships(): #ручная расстановка кораблей
    player_s_board.removing_all_ships()  # удаляем все ранее сгенерированные корабли
    player_s_board.removing_all_shots()  # очищаем все ходы, если игру запускаем повторно
    while True: #бесконечный цикл. нужен для того, чтобы была возможность запустить расстановку кораблей заново
        player_s_board.board_output() #выводим пустую доску, чтобы было видно размеры нашего поля и возможные координаты
        ship_1_3_cells = creating_a_ship(3) #принимаем корабль или ответ "new" для перезапуска расстановки кораблей
        if not (type(ship_1_3_cells) is Ship): #проверяем хотим ли заново запустить расстановку кораблей
            continue
        player_s_board.add_ships_on_board(ship_1_3_cells) #добавляем корабль на доску
        player_s_board.board_output() #выводим доску для наглядности, чтобы увидеть наш корабль
        ship_2_2_cells = creating_a_ship(2) #повторяем все тоже самое, только для других кораблей 3,2,2,1,1,1,1 палубных
        if not (type(ship_2_2_cells) is Ship):#проверяем хотим ли заново запустить расстановку кораблей
            player_s_board.removing_all_ships()
            continue
        player_s_board.add_ships_on_board(ship_2_2_cells)
        player_s_board.board_output()
        ship_3_2_cells = creating_a_ship(2)
        if not (type(ship_3_2_cells) is Ship):
            player_s_board.removing_all_ships()
            continue
        player_s_board.add_ships_on_board(ship_3_2_cells)
        player_s_board.board_output()
        ship_4_1_cells = creating_a_ship(1)
        if not (type(ship_4_1_cells) is Ship):
            player_s_board.removing_all_ships()
            continue
        player_s_board.add_ships_on_board(ship_4_1_cells)
        player_s_board.board_output()
        ship_5_1_cells = creating_a_ship(1)
        if not (type(ship_5_1_cells) is Ship):
            player_s_board.removing_all_ships()
            continue
        player_s_board.add_ships_on_board(ship_5_1_cells)
        player_s_board.board_output()
        ship_6_1_cells = creating_a_ship(1)
        if not (type(ship_6_1_cells) is Ship):
            player_s_board.removing_all_ships()
            continue
        player_s_board.add_ships_on_board(ship_6_1_cells)
        player_s_board.board_output()
        ship_7_1_cells = creating_a_ship(1)
        if not (type(ship_7_1_cells) is Ship):
            player_s_board.removing_all_ships()
            continue
        player_s_board.add_ships_on_board(ship_7_1_cells)
        break
    clear_console() #очищаем консоль, чтобы осталось только начало игры
    player_s_board.board_output() #выводим доску с кораблями игрока

def moves(player): #ход. объеденены ходы игрока и компьютера
    letters = ['А', 'Б', 'В', 'Г', 'Д', 'Е']
    numbers = ['1', '2', '3', '4', '5', '6']
    if player == "игрок":
        cell = input("Введите клетку для хода (пример: А2): ").upper() #вводим данные для хода
        if cell in computer_board.get_cages_with_shots(): #проверка на повтор
            raise ValueError("Ход повторяется. Сходите заново")
        if cell == "" or cell.upper()[0] not in letters or cell[1] not in numbers or len(cell) != 2: #проверка на корректность
            raise ValueError("Введены некорректные данные. Сходите заново")
        computer_board.shot(cell.upper()) #если данные хода корректны (не вызвались исключения ранее), то записываем в доску компьютера ход
        if checking_the_status_of_ships(computer_board, cell): #меняем статус корабля, если нужно
            if not end_of_game_check(computer_board): #проверка на конец игры (если статусы всех кораблей "потоплен")
                print("Выиграл игрок")
                raise EndOfTheGameError()
            raise PlayerHitRepeatMoveError() #если статус меняется, значит попали, занчит еще один ход
    elif player == "компьютер":
        while True: #запускаем бесконечный цикл, который идет до корректного хода компьютера (без повторов)
            coordinates = letters[randint(0, 5)] + numbers[randint(0, 5)] #рандомно берем клетку из возможных(из списков)
            if coordinates in player_s_board.get_cages_with_shots(): #если такой ход уже есть, то заново
                continue
            print(f"Компьютер сходил {coordinates}")
            player_s_board.shot(coordinates) #записываем выстрел в доску игрока
            if checking_the_status_of_ships(player_s_board, coordinates): #так же обновляем статус кораблей, если нужно
                if end_of_game_check(player_s_board): #и по статусу смотрим, не настал ли конец игры
                    print("Компьютер попал в корабль. Компьютер делает повторный ход")
                    continue #если конец игры еще не настал, то повторный ход путем запуска следующей итерации цикла
                else:
                    print("Выиграл компьютер")
                    raise EndOfTheGameError()
            break

def alternate_player_moves(): #функция поочередных ходов, начиная с игрока
    try: #ловим ошибку, которая вызывается при окончании игры
        while True: #бесконечны цикл ходов
            try: #ловим ошибку в ходе
                moves("игрок") #функция хода. чей ход передаем.
            except (ValueError, EndOfTheGameError, PlayerHitRepeatMoveError) as e: #непраильный ввод(ход повторяется некоректный ввод), конец игры, игрок попал и повторный ход
                print(e)
                if type(e).__name__ == "EndOfTheGameError": #если конец игры, то выходим из цикла ходов
                    break
                continue #если другие ошибки перехватываем, то нужно ввести ход еще раз (корректно или повторно). т.к. игрок хоит первым в этом цикле, то достаточно просто перезапустить нвоый цикл
            computer_board.board_output() #выводим доску компьютера, чтобы визуально видеть ход
            moves("компьютер") #функция хода. чей ход передаем.
            #if not end_of_game_check(player_s_board): #проверяем только конец игры.
            #    print("Выиграл компьютер")
            #    raise EndOfTheGameError()
            player_s_board.board_output() #вывожу в конце хода и доску игрока и доску компьютера
            computer_board.board_output() #доска компьютера получается дублируется, но так удобнее делать ход

    except EndOfTheGameError as e: #ловим конец игры после хода компьютера
        print(e)