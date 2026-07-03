#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: danicamp <danicamp@student.42porto.com>      +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/07/03 21:07:42 by danicamp            #+#    #+#            #
#   Updated: 2026/07/03 21:51:07 by danicamp           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random
from typing import Generator


def consume_event(acts: list[tuple[str, str]]
                  ) -> Generator[tuple[str, str], None, None]:
    while True:
        yield random.choice(acts)


def get_event() -> Generator[tuple[str, str], None, None]:
    actions: list[str] = [
                    "run",
                    "eat",
                    "sleep",
                    "grab",
                    "move",
                    "climb",
                    "swim"
                    ]
    players: list[str] = [
                    "Alice",
                    "Bob",
                    "Charlie",
                    "Dylan"
                ]
    while True:
        yield (random.choice(players), random.choice(actions))


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    for i in range(1000):
        resp: tuple[str, str] = next(get_event())
        print(f"Event {i}: Player {resp[0]} did action {resp[1]}")
    action_list: list[tuple[str, str]] = []
    for i in range(10):
        action_list.append(next(get_event()))
    print(f"Built list of 10 events: {action_list}")
    for i in range(10):
        action_tuple: tuple[str, str] = next(consume_event(action_list))
        print(f"Got event from list: {action_tuple}")
        action_list.remove(action_tuple)
        print(f"Remains in list: {action_list}")
