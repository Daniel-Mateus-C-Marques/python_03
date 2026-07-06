#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_score_analytics.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/02 18:25:22 by danicamp            #+#    #+#            #
#   Updated: 2026/07/06 13:16:43 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    players: list[float] = []
    for arg in sys.argv[1:]:
        try:
            players += [float(arg)]
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if len(players) == 0:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")
        return
    print(f"Scores processed: {players}")
    print(f"Total players: {len(players)}")
    print(f"Total score: {sum(players)}")
    print(f"Average scores: {sum(players) / len(players)}")
    print(f"High score: {max(players)}")
    print(f"Low score: {min(players)}")
    print(f"Score range: {max(players) - min(players)}")


if __name__ == "__main__":
    ft_score_analytics()
