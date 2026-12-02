# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_inventory_system.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:45:03 by tschwab           #+#    #+#             #
#    Updated: 2026/12/02 17:30:45 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

import sys


def parsing() -> dict[str, int]:

    inv: dict[str, int] = {}

    for items in sys.argv[1:]:
        item = items.split(":")
        if len(item) != 2:
            print(f"Error - invalid parameter {items!r}")
            continue
        if item[0] in inv:
            print(f"Redundant item {item[0]!r} - discarding")
            continue
        if not item[0]:
            print(f"Error - invalid parameter {items!r}")
            continue
        try:
            value = int(item[1])
            if value < 0:
                raise ValueError("quantity can't be negative")
            inv[item[0]] = value
        except ValueError as e:
            print(f"Quantity error for {item[0]!r}: {e}")
    return inv


def percent_for_item(inv: dict[str, int], tot: int) -> None:

    most: str = list(inv)[0]
    least: str = list(inv)[0]
    if tot != 0:
        for item in inv:
            if inv[most] < inv[item]:
                most = item
            if inv[least] > inv[item]:
                least = item
            percent = inv[item] / tot * 100
            print(f"Item {item} represents {percent:.1f}%")
    print(f"Item most abundant: {most} with quantity {inv[most]}")
    print(f"Item least abundant: {least} with quantity {inv[least]}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    inventory = parsing()
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory)}")
    length = len(inventory)

    if length >= 1:
        total = sum(inventory.values())
        if length == 1:
            print(f"Total quantity of the item: {total}")
        else:
            print(f"Total quantity of the {length} items: {total}")
        percent_for_item(inventory, total)
    else:
        print("Nothing present in the inventory")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
