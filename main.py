from Checks import checking_and_entering_yes_and_no
from Actions_Create_Moves import player_s_board, computer_board, ship_generation_automatically, \
                            creating_ships, alternate_player_moves



launching_a_new_game = checking_and_entering_yes_and_no('Вы хотите сыграть в морской бой? Y = "да" N = "нет" : ') #спрашиваем о желании сыграть и стоит проверка на правильлность ввода "Y" "N"

while launching_a_new_game == "Y": #цикл начинает игру, пока человек выбирает играть
    automatic_player_generation = checking_and_entering_yes_and_no("Хотите сгенерировать корабли автоматически? Y - да, N - нет, добавлять корабли вручную: ") #есть возможность сгенерировать корабли или расставить вручную. Опять проверка на правильлность ввода "Y" "N"
    if automatic_player_generation == "Y":
        ship_generation_automatically(player_s_board) #автоматическая генерация кораблей для человека
    else:
        creating_ships() #ручная генерация кораблей
    ship_generation_automatically(computer_board) #автоматическая генерация кораблей для компьютера
    alternate_player_moves() #поочередные ходы (выстрелы по полю), начиная с человека.

    launching_a_new_game = checking_and_entering_yes_and_no('Вы хотите сыграть в морской бой? Y = "да" N = "нет" : ') #после победы кого-либо (окончании игры) спрашиваем будем ли еще играть