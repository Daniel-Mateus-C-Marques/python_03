#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/03 22:01:02 by danicamp            #+#    #+#            #
#   Updated: 2026/07/03 22:25:37 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    players: list[str] = ['Alice',
                          'bob',
                          'Charlie',
                          'dylan',
                          'Emma',
                          'Gregory',
                          'john',
                          'kevin',
                          'Liam'
                          ]
    cap_players: list[str] = [player.capitalize() for player in players]
    only_cap: list[str] = [player for player in players
                           if player == player.capitalize()]
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {cap_players}")
    print(f"New list of capitalized names only:{only_cap}\n")
    points_dict: dict[str, int] = {player: random.randint(10, 1000)
                                   for player in players}
    print(f"Score dict: {points_dict}")
    average = sum(points_dict.values())/len(points_dict)
    print(f"Score average is {average:.2f}")
    higher_dict: dict[str, int] = {player: value
                                   for player, value in points_dict.items()
                                   if value > average}
    print(f"High scores: {higher_dict}")
