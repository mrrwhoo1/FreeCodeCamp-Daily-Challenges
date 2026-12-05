"""
Array Diff
Given two arrays with strings values, return a new array containing all the values that appear in only one of the arrays.
The returned array should be sorted in alphabetical order.
"""
def array_diff(arr1, arr2):
    
    combined = []
    if sorted(arr1) == sorted(arr2):
        return []
    for word in arr1:
        combined.append(word)
    for word2 in arr2:
        combined.append(word2)

    result = []
    for num in combined:
        if combined.count(num) < 2:
            result.append(num)

    return sorted(result)  
