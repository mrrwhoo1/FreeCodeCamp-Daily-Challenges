"""
Perfect Square

Given an integer, determine if it is a perfect square.

    A number is a perfect square if you can multiply an integer by itself to achieve the number. For example, 9 is a perfect square because you can multiply 3 by itself to get it.
"""

def is_perfect_square(n):

    nums = [*range (1,100000)]

    if n == 0:
        return True 
    
    for i in nums:
        if i*i == n:
            return True 
    return False 

