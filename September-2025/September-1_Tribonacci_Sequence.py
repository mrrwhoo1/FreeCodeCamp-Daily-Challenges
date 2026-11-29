def tribonacci_sequence(start_sequence, length):

    return_values = start_sequence.copy()
    print(len(return_values))

    if length == 1:
        return [return_values[0]]
    if length == 0:
        return []
    if length == 2:
        return [return_values[0], return_values[1]]

    while len(return_values) < length:
        next_value = return_values[-1] + return_values[-2] + return_values[-3]
        return_values.append(next_value)
    return return_values
