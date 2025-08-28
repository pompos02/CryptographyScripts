import math
import random
import time

def lehman_method(n, time_limit):
    
    start_time = time.time()
    ub = int(n ** (1 / 3)) + 1
    for d in range(2, math.isqrt(ub) + 1):
        if n % d == 0:
            return d, n // d
    
    for k in range(1, ub):
        if time.time() - start_time > time_limit:
            break  
        lower_bound = math.isqrt(4 * k * n)
        upper_bound = math.isqrt(4 * k * n) + int(n ** (1 / 6) / (4 * k ** (1 / 2))) +1
        for a in range(lower_bound, upper_bound + 1):
            if time.time() - start_time > time_limit:
                break  
            b_squared = a ** 2 - 4 * k * n
            if b_squared >= 0:
                b = math.sqrt(b_squared)  

                if b.is_integer():
                    b = int(b)  
                    d = math.gcd(a - b, n)
                    if d > 1 and d < n:  
                        return d, n // d
    return None


