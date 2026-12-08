"""
2nd Largest
Given an array, return the second largest distinct number.
"""

def second_largest(arr):
    clean = list(set(arr))

    largest = max(clean)
    second = 0

    for i in clean:
        if i < largest and i > second:
            second = i

    return second
