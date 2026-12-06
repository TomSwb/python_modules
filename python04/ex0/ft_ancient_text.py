#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_ancient_text.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:44:56 by tschwab           #+#    #+#             #
#    Updated: 2026/12/06 12:04:53 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

import sys
import typing


def show(f: typing.IO[str], file_name: str) -> None:
    try:
        data = f.read()
        print("---\n")
        print(f"{data}")
        print("---")
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file {file_name!r}: {e}")
    finally:
        f.close()
        print(f"File {file_name!r} closed.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        try:
            file_name = sys.argv[1]
            print(f"Accessing file {file_name!r}")
            f = open(sys.argv[1])
            show(f, file_name)
        except OSError as e:
            print(f"Error opening file {file_name!r}: {e}")
