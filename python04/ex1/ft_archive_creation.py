#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_archive_creation.py                             :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:45:48 by tschwab           #+#    #+#             #
#    Updated: 2026/12/06 12:57:45 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

import sys
import typing


def read_file(fd: typing.IO[str], file: str) -> str | None:
    try:
        data = fd.read()
        return data
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error reading file {file!r}: {e}")
        return None


def transform(data: str) -> str:
    result = ""
    for c in data:
        if c == '\n':
            result += "#\n"
        else:
            result += c
    if not result or result.endswith("\n"):
        return result
    else:
        result += "#"
        return result


def write_file(data: str) -> None:
    print("---\n")
    print(data)
    print("---")


def save_file(data: str, file: str) -> None:
    try:
        fd = open(file, "w")
        try:
            fd.write(data)
            print(f"Data saved in file {file!r}.\n")
        except OSError as e:
            print(f"Error writing into {file!r}: {e}")
        finally:
            fd.close()
    except OSError as e:
        print(f"Error opening file {file!r}: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        try:
            file = sys.argv[1]
            print(f"Accessing file {file!r}")
            fd = open(file)
            data = read_file(fd, file)
            if data is not None:
                write_file(data)
            fd.close()
            print(f"File {file!r} closed.")
            if data is not None:
                print("\nTransform data:")
                new_data = transform(data)
                write_file(new_data)
                try:
                    new = input("Enter new file name (or empty): ")
                    new = new.strip()
                    if not new:
                        print("Not saving data.")
                    else:
                        print(f"Saving data to {new!r}")
                        save_file(new_data, new)
                except EOFError:
                    print("\nNot saving data.")
        except OSError as e:
            print(f"Error opening file {file!r}: {e}")
