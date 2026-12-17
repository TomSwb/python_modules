#!/usr/bin/env python3

import sys
import typing


def read_file(fd: typing.IO[str], file: str) -> str | None:
    try:
        data = fd.read()
        return data
    except (OSError, UnicodeDecodeError) as e:
        sys.stdout.flush()
        sys.stderr.write(f"[STDERR] Error reading file {file!r}: {e}\n")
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


def save_to_file(data: str, file: str) -> None:
    try:
        fd = open(file, "w")
        try:
            fd.write(data)
            print(f"Data saved in file {file!r}.\n")
        except OSError as e:
            sys.stdout.flush()
            sys.stderr.write(f"[STDERR] Error writing into {file!r}: {e}\n")
            print("Data not saved.\n")
        finally:
            fd.close()
    except OSError as e:
        sys.stdout.flush()
        sys.stderr.write(f"[STDERR] Error opening file {file!r}: {e}\n")
        print("Data not saved.\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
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
                sys.stdout.write("Enter new file name (or empty): ")
                sys.stdout.flush()
                try:
                    new = sys.stdin.readline()
                    if not new:
                        print("\nNot saving data.")
                    else:
                        new = new.strip()
                        if not new:
                            print("Not saving data.")
                        else:
                            print(f"Saving data to {new!r}")
                            save_to_file(new_data, new)
                except KeyboardInterrupt as e:
                    print(f"\n{e.__class__.__name__}: Not saving data.")
        except OSError as e:
            sys.stdout.flush()
            sys.stderr.write(f"[STDERR] Error opening file {file!r}: {e}\n")
