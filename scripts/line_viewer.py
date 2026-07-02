#!/usr/bin/env python3

import json
import sys
from pathlib import Path

JSON_FILE = Path(__file__).parent.parent / "data" / "stations.json"


def get_line_stations(line_number):
    with open(JSON_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)

    forward = []
    reverse = []

    for station_code, station_data in data.items():
        for pos in station_data.get('positions', []):
            if pos['line'] == line_number:
                station_info = {
                    'code': station_code,
                    'name': station_data['name'],
                    'position': pos['position']
                }
                if pos['is_forward']:
                    forward.append(station_info)
                else:
                    reverse.append(station_info)

    forward.sort(key=lambda x: x['position'])
    reverse.sort(key=lambda x: x['position'])

    return forward, reverse


def display_line(line_number):
    forward, reverse = get_line_stations(line_number)

    if not forward and not reverse:
        print(f"line {line_number} not found")
        return

    print(f"\n{'='*60}")
    print(f"line {line_number}")
    print(f"{'='*60}")

    if forward:
        origin = forward[0]['name']
        dest = forward[-1]['name']
        print(f"\nfrom {origin} to {dest} ({len(forward)} stations)")
        print("-" * 50)
        for i, station in enumerate(forward, 1):
            print(f"  {i:2d}. {station['name']} ({station['code']})")
        print("-" * 50)

    if reverse:
        origin = reverse[0]['name']
        dest = reverse[-1]['name']
        print(f"\nfrom {origin} to {dest} ({len(reverse)} stations)")
        print("-" * 50)
        for i, station in enumerate(reverse, 1):
            print(f"  {i:2d}. {station['name']} ({station['code']})")
        print("-" * 50)


def main():
    if len(sys.argv) > 1:
        line_number = int(sys.argv[1])
        display_line(line_number)
        return

    print("enter a line number to see its stations in both directions.")
    print("examples: 101, 106, 215, 400, 901")
    print()

    while True:
        user_input = input("enter line number: ").strip()
        if not user_input:
            continue

        if not user_input.isdigit():
            print("please enter a valid number")
            continue

        line_number = int(user_input)
        display_line(line_number)
        print()


if __name__ == "__main__":
    main()