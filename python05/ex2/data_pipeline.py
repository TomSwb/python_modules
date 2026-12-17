#!/usr/bin/env python3

# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#    data_pipeline.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: tschwab <tschwab@student.42lausanne.ch>    +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/11/19 18:48:40 by tschwab           #+#    #+#             #
#    Updated: 2026/12/07 19:09:59 by tschwab          ###   ########.ch       #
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


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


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
        print("\n== DataStream statistics ==")
        if self._processors:
            for proc in self._processors:
                name, total, remains = proc.statistics()
                print(f"{name}: total {total} item{'s' if total != 1 else ''}"
                      f" processed, remaining {remains} on processor")
        else:
            print("No processor found, no data")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            _, _, count = proc.statistics()
            lst: list[tuple[int, str]] = []
            times = min(nb, count)
            for _ in range(times):
                lst.append(proc.output())
            if not lst:
                print(f"{proc.name}: Nothing to export")
            else:
                plugin.process_output(lst)


class CsvExportPlugin:
    @staticmethod
    def clean_v(v: str) -> str:
        if any(c in v for c in ',"\n'):
            clean = v.replace('"', '""')
            return f'"{clean}"'
        return v

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        res = ",".join(self.clean_v(v) for _, v in data)
        print(res)


class JsonExportPlugin:
    @staticmethod
    def clean_v(v: str) -> str:
        clean = v.replace("\\", "\\\\").replace('"', '\\"')
        return clean

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        res = ", ".join(f'"item_{k}": "{self.clean_v(v)}"' for k, v in data)
        print("{" + res + "}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===\n")

    proc_num = NumericProcessor()
    proc_text = TextProcessor()
    proc_log = LogProcessor()
    csv_plugin = CsvExportPlugin()
    json_plugin = JsonExportPlugin()

    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Processors\n")
    stream.register_processor(proc_num)
    stream.register_processor(proc_text)
    stream.register_processor(proc_log)
    data1 = ['Hello world', [3.14, -1, 2.71],
             [{'log_level': 'WARNING',
               'log_message': 'Telnet access! Use ssh instead'},
              {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
             42, ['Hi', 'five']]
    print(f"Send first batch of data on stream: {data1}")
    stream.process_stream(data1)
    stream.print_processors_stats()

    extract = 3
    print(f"\nSend {extract} processed data from each "
          f"processor to a CSV plugin:")
    stream.output_pipeline(extract, csv_plugin)
    stream.print_processors_stats()

    data2 = [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
             [{'log_level': 'ERROR', 'log_message': '500 server crash'},
             {'log_level': 'NOTICE',
              'log_message': 'Certificate expires in 10 days'}],
             [32, 42, 64, 84, 128, 168], 'World hello']
    print(f"\nSend another batch of data: {data2}")
    stream.process_stream(data2)
    stream.print_processors_stats()

    extract = 5
    print(f"\nSend {extract} processed data from each "
          f"processor to a JSON plugin:")
    stream.output_pipeline(extract, json_plugin)
    stream.print_processors_stats()
