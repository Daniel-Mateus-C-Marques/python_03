#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_coordinate_system.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/03 12:38:13 by danicamp            #+#    #+#            #
#   Updated: 2026/07/03 17:50:21 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates: list[str] = input("Enter new coordinates as "
                                       "floats in format "
                                       "'x,y,z': ").split(",")
        coord: list[float] = []
        try:
            if len(coordinates) != 3:
                raise ValueError("Invalid syntax")
        except Exception as e:
            print(f"{e}")
            continue
        for pos in coordinates:
            try:
                coord.append(float(pos))
            except ValueError:
                print(f"Error on parameter '{pos}': "
                      f"could not convert string to float: '{pos}'")
        if len(coord) == 3:
            positions: tuple[float, float, float] = (coord[0], coord[1],
                                                     coord[2])
            break
    return positions


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: ({pos1[0]}, {pos1[1]}, {pos1[2]})")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    center = math.sqrt((pos1[0]-0)**2 + (pos1[1]-0)**2 + (pos1[2]-0)**2)
    print(f"Distance to center: {center:.4f}\n")
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    center = math.sqrt((pos2[0]-pos1[0])**2 + (pos2[1]-pos1[1])**2 +
                       (pos2[2]-pos1[2])**2)
    print(f"Distance to center: {center:.4f}")
