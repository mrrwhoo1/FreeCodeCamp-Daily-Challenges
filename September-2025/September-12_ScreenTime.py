"""
    Screen Time

Given an input array of seven integers, representing a week's time, where each integer is the amount of hours spent on your phone that day, determine if it is too much screen time based on these constraints:

    If any single day has 10 hours or more, it's too much.
    If the average of any three days in a row is greater than or equal to 8 hours, it’s too much.
    If the average of the seven days is greater than or equal to 6 hours, it's too much.

"""


def too_much_screen_time(hours):

    if max(hours) >= 10:
        return True

    for i in range(2, len(hours)):
        current = hours[i]
        prev = hours[i - 1]
        prev_prev = hours[i - 2]

        if (current + prev + prev_prev) / 3 >= 8:
            return True

    if sum(hours) / len(hours) >= 6:
        return True

    return False


print(too_much_screen_time([7, 8, 8, 4, 2, 2, 3]))
