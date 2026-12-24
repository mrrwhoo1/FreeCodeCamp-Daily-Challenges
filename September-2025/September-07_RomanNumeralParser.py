"""
Roman Numeral Parser

Given a string representing a Roman numeral, return its integer value.

Roman numerals consist of the following symbols and values:
Symbol 	Value
I 	1
V 	5
X 	10
L 	50
C 	100
D 	500
M 	1000

    Numerals are read left to right. If a smaller numeral appears before a larger one, the value is subtracted. Otherwise, values are added.

"""


def parse_roman_numeral(numeral):

    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    total = values[numeral[0]]

    for i in range(1, len(numeral)):
        current = numeral[i]
        prev = numeral[i - 1]

        print(current)

        if values[prev] < values[current]:
            total += values[current] - 2 * values[prev]

        else:
            total += values[current]

    return total
