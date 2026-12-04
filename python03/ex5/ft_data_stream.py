# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_data_stream.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:45:01 by tschwab           #+#    #+#             #
#    Updated: 2026/12/04 07:55:31 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

import random
from typing import Generator


def gen_event() -> Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = ["run", "eat", "sleep", "grab", "move", "climb", "swim",
               "release", "use"]
    while True:
        res_player = random.choice(players)
        res_action = random.choice(actions)
        result = (res_player, res_action)
        yield result


def consume_event(lst: list[tuple[str, str]]
                  ) -> Generator[tuple[str, str], None, None]:
    while len(lst) != 0:
        i = random.randrange(len(lst))
        res = lst[i]
        del lst[i]
        yield res


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")

    gen = gen_event()
    for i in range(1000):
        name, action = next(gen)
        print(f"Event {i}: Player {name} did action {action}")

    lst: list[tuple[str, str]] = []
    for _ in range(10):
        lst += [next(gen)]
    print(f"Built list of 10 events: {lst}")

    for event in consume_event(lst):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {lst}")
