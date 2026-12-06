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


def read_file(fd: typing.IO[str], file: str) -> None:
    try:
        data = fd.read()
        print("---\n")
        print(data)
        print("---")
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file {file!r}: {e}")
    finally:
        fd.close()
        print(f"File {file!r} closed.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        try:
            file = sys.argv[1]
            print(f"Accessing file {file!r}")
            fd = open(file)
            read_file(fd, file)
        except OSError as e:
            print(f"Error opening file {file!r}: {e}")
