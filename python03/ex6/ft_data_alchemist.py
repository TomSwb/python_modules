# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_data_alchemist.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:44:59 by tschwab           #+#    #+#             #
#    Updated: 2026/12/04 08:26:07 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")

    players = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john',
               'kevin', 'Liam']
    print(f"Initial list of players: {players}")

    caps_players = [p.capitalize() for p in players]
    print(f"New list with all names capitalized: {caps_players}")

    caps_only_player = [p for p in players if p[0].isupper()]
    print(f"New list of capitalized names only: {caps_only_player}\n")

    players_with_scores = {p: random.randint(1, 1000) for p in caps_players}
    print(f"Score dict: {players_with_scores}")

    d = players_with_scores
    length = len(d)
    total = sum(d[k] for k in d)
    average = total / length
    print(f"Score average is {round(average, 2)}")

    high_scorer = {k: d[k] for k in d if d[k] > average}
    print(f"High scores: {high_scorer}")
