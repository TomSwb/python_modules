#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    data_processor.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:47:47 by tschwab           #+#    #+#             #
#    Updated: 2026/11/19 18:47:48 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._items: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        try:
            item = self._rank, self._items.pop(0)
            self._rank += 1
            return item
        except IndexError:
            raise IndexError("Output Index Error: no data"
                             " left in processor") from None


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return ((isinstance(data, (int, float)) and not isinstance(data, bool))
                or (isinstance(data, list)
                    and all(isinstance(x, (int, float))
                            and not isinstance(x, bool) for x in data)))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        values = data if isinstance(data, list) else [data]
        self._items.extend(str(x) for x in values)


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return (isinstance(data, str)
                or (isinstance(data, list)
                and all(isinstance(x, str) for x in data)))

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        values = data if isinstance(data, list) else [data]
        self._items.extend(values)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return ((isinstance(data, dict) and all(isinstance(k, str)
                 and isinstance(v, str) for k, v in data.items()))
                or (isinstance(data, list) and all(isinstance(x, dict)
                    and all(isinstance(k, str) and isinstance(v, str)
                    for k, v in x.items()) for x in data)))

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        entries = data if isinstance(data, list) else [data]
        self._items.extend(": ".join(x.values()) for x in entries)


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    proc_num = NumericProcessor()

    test1 = 42
    result = proc_num.validate(test1)
    print(f" Trying to validate input '{test1}': {result}")

    test2 = "Hello"
    result = proc_num.validate(test2)
    print(f" Trying to validate input {test2!r}: {result}")

    try:
        test3 = "foo"
        print(f" Test invalid ingestion of string {test3!r}"
              f" without prior validation:")
        proc_num.ingest(test3)
    except Exception as e:
        print(f" Got exception: {e}")

    test4: list[int | float] = [1, 2, 3, 4, 5]
    print(f" Processing data: {test4}")
    proc_num.ingest(test4)
    extract_amount = 3
    print(f" Extracting {extract_amount} "
          f"value{'s' if extract_amount > 1 else ''}...")
    for _ in range(extract_amount):
        rank, value = proc_num.output()
        print(f" Numeric value {rank}: {value}")

    print("\nTesting Text Processor...")
    proc_text = TextProcessor()

    test5 = 42
    result = proc_text.validate(test5)
    print(f" Trying to validate input '{test5}': {result}")

    test6: list[str] = ["Hello", "Nexus", "World"]
    result = proc_text.validate(test6)
    print(f" Trying to validate input {test6!r}: {result}")
    print(f" Processing data: {test6}")
    proc_text.ingest(test6)
    extract_amount = 1
    print(f" Extracting {extract_amount} "
          f"value{'s' if extract_amount > 1 else ''}...")
    for _ in range(extract_amount):
        rank, value = proc_text.output()
        print(f" Text value {rank}: {value}")

    print("\nTesting Log Processor...")
    proc_log = LogProcessor()

    test7 = "Hello"
    result = proc_log.validate(test7)
    print(f" Trying to validate input {test7!r}: {result}")

    test8: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}
    ]
    result = proc_log.validate(test8)
    print(f" Trying to validate input {test8!r}: {result}")
    print(f" Processing data: {test8}")
    proc_log.ingest(test8)
    extract_amount = 2
    print(f" Extracting {extract_amount} "
          f"value{'s' if extract_amount > 1 else ''}...")
    for _ in range(extract_amount):
        rank, value = proc_log.output()
        print(f" Log entry {rank}: {value}")
