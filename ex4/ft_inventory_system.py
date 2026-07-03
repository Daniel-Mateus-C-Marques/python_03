#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/03 16:06:55 by danicamp            #+#    #+#            #
#   Updated: 2026/07/03 16:41:55 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def ft_inventory_system() -> None:
    inventory: dict[int] = {}
    for arg in sys.argv[1:]:
        try:
            if ":" in arg:
                item: list[str] = arg.split(":")
        except Exception:
            ValueError("Invalid syntax")
            continue
        try:
            inventory[item[0]] = int(item[1])
        except Exception as e:
            print(f"Quantity error for '{item[0]}': {e}: '{item[1]}'")
            continue
    # print(f"{inventory}")


if __name__ == "__main__":
    ft_inventory_system()
