"""
Caught Speeding

Given an array of numbers representing the speed at which vehicles were observed traveling, and a number representing the speed limit, return an array with two items, the number of vehicles that were speeding, followed by the average amount beyond the speed limit of those vehicles.

    If there were no vehicles speeding, return [0, 0].
"""

def speeding(speeds, limit):
    over_speed = []
    for i in speeds:
        if i > limit:
            over_speed.append(i)    
    total = 0
    for i in over_speed:
        total += i - limit
        
    if len(over_speed) == 0:
        return [0,0]
    average_speed = total / len(over_speed)

    return [len(over_speed), average_speed]
