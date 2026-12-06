"""
Missing Numbers
Given an array of integers from 1 to n, inclusive, return an array of all the missing integers between 1 and n (where n is the largest number in the given array).

The given array may be unsorted and may contain duplicates.
The returned array should be in ascending order.
If no integers are missing, return an empty array.
"""

def find_missing_numbers(arr):
    fix = set(sorted(arr))
    first = min(fix)
    last = max(fix)

    result = [ ]

    for i in range(first,last+1):
        if i not in fix:
            result.append(i)
    return result
print(find_missing_numbers([3, 1, 4, 1, 5, 9]))
