#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    data_stream.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:48:16 by tschwab           #+#    #+#             #
#    Updated: 2026/12/07 18:55:39 by tschwab          ###   ########.ch       #
#                                                                             #
# *************************************************************************** #

import typing
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    name: str

    def __init__(self) -> None:
        self._items: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        try:
            item = self._rank, self._items.pop(0)
            self._rank += 1
            return item
        except IndexError:
            raise IndexError("Output Index Error: no data"
                             " left in processor") from None

    def statistics(self) -> tuple[str, int, int]:
        remaining = len(self._items)
        total = remaining + self._rank
        return self.name, total, remaining


class NumericProcessor(DataProcessor):
    name = "Numeric Processor"

    def validate(self, data: typing.Any) -> bool:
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
    name = "Text Processor"

    def validate(self, data: typing.Any) -> bool:
        return (isinstance(data, str)
                or (isinstance(data, list)
                and all(isinstance(x, str) for x in data)))

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        values = data if isinstance(data, list) else [data]
        self._items.extend(values)


class LogProcessor(DataProcessor):
    name = "Log Processor"

    def validate(self, data: typing.Any) -> bool:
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


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for x in stream:
            for proc in self._processors:
                if proc.validate(x):
                    proc.ingest(x)
                    break
            else:
                print(f"DataStream error - Can't process element"
                      f" in stream: {x}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if self._processors:
            for proc in self._processors:
                name, total, remains = proc.statistics()
                print(f"{name}: total {total} item{'s' if total != 1 else ''}"
                      f" processed, remaining {remains} on processor")
        else:
            print("No processor found, no data")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")

    proc_num = NumericProcessor()
    proc_text = TextProcessor()
    proc_log = LogProcessor()

    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    stream.register_processor(proc_num)
    data = ['Hello world', [3.14, -1, 2.71],
            [{'log_level': 'WARNING',
             'log_message': 'Telnet access! Use ssh instead'},
             {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
            42, ['Hi', 'five']]
    print(f"Send first batch of data on stream: {data}")
    stream.process_stream(data)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    stream.register_processor(proc_text)
    stream.register_processor(proc_log)
    print("Send the batch again")
    stream.process_stream(data)
    stream.print_processors_stats()

    extract_num = 3
    extract_text = 2
    extract_log = 1
    print(f"\nConsume some elements from the data processors: "
          f"Numeric: {extract_num}, Text: {extract_text}, Log: {extract_log}")
    for _ in range(extract_num):
        proc_num.output()
    for _ in range(extract_text):
        proc_text.output()
    for _ in range(extract_log):
        proc_log.output()
    stream.print_processors_stats()
