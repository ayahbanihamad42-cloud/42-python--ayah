#!/usr/bin/env python3

table = 0

while table <= 10:
    line = f"Table of {table}:"
    multiplier = 0

    while multiplier <= 10:
        line += f" {table * multiplier}"
        multiplier += 1

    print(line)
    table += 1
