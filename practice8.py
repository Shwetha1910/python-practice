# A program that checks the streak of heads and tails and gives back the percentage of occurence, here it checks for six times
import random
number_of_streaks = 0
for experiment_number in range(10000): # Run 100,000 experiments total.
    empty_list = []
    # Code that creates a list of 100 'heads' or 'tails' values
    for i in range(100):
        coin_side = random.randint(0, 1)
        if coin_side == 0:
            coin_side = 'H'
        else:
            coin_side = 'T'
        empty_list.append(coin_side)
    # Code that checks if there is a streak of 6 heads or tails in a row
    for i in range(0, 95):
        streak_list = empty_list[i:i + 6]
        heads_streak = ['H', 'H', 'H', 'H', 'H', 'H']
        tails_streak = ['T', 'T', 'T', 'T', 'T', 'T']
        if streak_list == heads_streak or streak_list == tails_streak:
            number_of_streaks += 1
            break

print('Chance of streak: %s%%' % (number_of_streaks / 100))
