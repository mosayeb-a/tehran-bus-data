#!/usr/bin/env python3

import json
from pathlib import Path

JSON_FILE = Path(__file__).parent.parent / "data" / "stations.json"


def analyze_data():
    with open(JSON_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)

    total_stations = len(data)

    all_lines = set()
    line_station_count = {}

    for station in data.values():
        for pos in station.get('positions', []):
            line = pos['line']
            all_lines.add(line)

            if line not in line_station_count:
                line_station_count[line] = 0
            line_station_count[line] += 1

    total_lines = len(all_lines)

    lines_by_range = {
        'brt daytime (101-110)': [l for l in all_lines if 101 <= l <= 110],
        'brt night (901-910)': [l for l in all_lines if 901 <= l <= 910],
        'brt special (121-171)': [l for l in all_lines if 121 <= l <= 171],
        'regular bus (201-399)': [l for l in all_lines if 201 <= l <= 399],
        'feeder (400-499)': [l for l in all_lines if 400 <= l <= 499],
        'express (700-799)': [l for l in all_lines if 700 <= l <= 799],
        'special services (800-899)': [l for l in all_lines if 800 <= l <= 899],
    }

    lines_with_most_stations = sorted(line_station_count.items(), key=lambda x: x[1], reverse=True)[:10]

    return {
        'total_stations': total_stations,
        'total_lines': total_lines,
        'lines_by_range': lines_by_range,
        'lines_with_most_stations': lines_with_most_stations,
    }


def display_summary(stats):
    print(f"\n{'='*60}")
    print("bus network summary")
    print(f"{'='*60}")

    print(f"\ntotal stations: {stats['total_stations']:,}")
    print(f"total lines: {stats['total_lines']}")

    print("\nline types:")
    for name, lines in stats['lines_by_range'].items():
        print(f"  {name}: {len(lines)} lines")

    print("\nlines with most stations:")
    for line, count in stats['lines_with_most_stations']:
        print(f"  line {line}: {count} stations")

    print(f"\n{'='*60}")


def main():
    stats = analyze_data()
    display_summary(stats)


if __name__ == "__main__":
    main()