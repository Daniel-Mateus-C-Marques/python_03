#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_command_quest.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/02 18:12:54 by danicamp            #+#    #+#            #
#   Updated: 2026/07/02 18:22:34 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def ft_command_quest() -> None:
    print("=== Command Quest ===")
    length: int = len(sys.argv)
    i: int = 1
    print(f"Program name: {sys.argv[0]}")
    if length > 1:
        print(f"Arguments provided: {length - 1}")
        while i < length:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {length}")


if __name__ == "__main__":
    ft_command_quest()
