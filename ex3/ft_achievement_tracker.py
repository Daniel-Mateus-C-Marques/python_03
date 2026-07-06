#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/03 13:29:07 by danicamp            #+#    #+#            #
#   Updated: 2026/07/03 15:28:23 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


def gen_player_achievements(achievements: set[str]) -> set[str]:
    return set(random.sample(list(achievements), random.randint(3, 10)))


if __name__ == "__main__":
    achievements: set[str] = {
        "Crafting Genius",
        "Strategist",
        "World Savior",
        "Speed Runner",
        "Survivor",
        "Master Explorer",
        "Treasure Hunter",
        "Unstoppable",
        "First Steps",
        "Collector Supreme",
        "Untouchable",
        "Sharp Mind",
        "Boss Slayer",
        "Hidden Path Finder"
    }
    print("=== Achievement Tracker System ===\n")
    alice = gen_player_achievements(achievements)
    bob = gen_player_achievements(achievements)
    charlie = gen_player_achievements(achievements)
    dylan = gen_player_achievements(achievements)
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print("All distinct achievements: "
          f"{set.union(alice, bob, charlie, dylan)}\n")
    print("Common achievements: "
          f"{set.intersection(alice, bob, charlie, dylan)}\n")
    print(f"Alice is missing: {achievements.difference(alice)}")
    print(f"Bob is missing: {achievements.difference(bob)}")
    print(f"Charlie is missing: {achievements.difference(charlie)}")
    print(f"Dylan is missing: {achievements.difference(dylan)}")
