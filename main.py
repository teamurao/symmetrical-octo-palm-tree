import random
import time

player_score = 0
comp_score = 0
round = 1

while round <= 3:
    player = input('камень/ножницы/бумага: ').lower()
    comp = random.choice(['камень', 'ножницы', 'бумага'])
    print('Ход компьютера: ', comp)
    
    if (player == "камень" and comp == "ножницы") or \
        (player == "ножницы" and comp == "бумага") or \
        (player == "бумага" and comp == "камень"):
        player_score += 1
        print('Победа игрока 1!')
    elif player == comp:
        print('Ничья')
    else:
        comp_score += 1
        print('Победил компьютер!')
    round += 1

print('\nПосле 3 раундов: ')
print('Очки пользователя: ', player_score)
print('Очки компьютера: ', comp_score)

if player_score > comp_score:
    print('По итогам победил пользователь!')
else:
    print('По итогам победил компьютер!')
