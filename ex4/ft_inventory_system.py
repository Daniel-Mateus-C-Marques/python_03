#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/03 16:06:55 by danicamp            #+#    #+#            #
#   Updated: 2026/07/03 18:38:20 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        try:
            if ":" not in arg:
                raise ValueError("Error - invalid syntax")
        except Exception as e:
            print(f"{e}")
            continue
        item: list[str] = arg.split(":")
        try:
            if item[0] in inventory:
                raise ValueError(f"Redundant item '{item[0]}' - discarding")
        except Exception as e:
            print(f"{e}")
            continue
        try:
            inventory[item[0]] = int(item[1])
        except Exception as e:
            print(f"Quantity error for '{item[0]}': {e}")
            continue
    print(f"Got inventory: {inventory}")
    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    for equipament in inventory:
        porcentagem = (inventory[equipament]/total)*100
        print(f"Item {equipament} represents {porcentagem:.1f}%")
    maxi: int = max(inventory.values())
    mini: int = min(inventory.values())
    for equipament in inventory:
        if inventory[equipament] == maxi:
            print(f"Item most abundant: {equipament} with "
                  f"quantity {maxi}")
            break
    for equipament in inventory:
        if inventory[equipament] == mini:
            print(f"Item most abundant: {equipament} with "
                  f"quantity {mini}")
            break
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
