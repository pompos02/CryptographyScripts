import random
import sympy
import time

def fermat_primality_test(n):

    a = random.randint(2, n-1)
    if sympy.gcd(a, n) > 1:
        return True
    
    if pow(a, n-1, n) == 1:
        return False
    
    return True

num1 = 835335 * 2**39014 + 1
num2 = 835335 * 2**39014 - 1

start_time_num1 = time.time()
is_num1_prime = fermat_primality_test(num1)
end_time_num1 = time.time()
time_taken_num1 = end_time_num1 - start_time_num1


start_time_num2 = time.time()
is_num2_prime = fermat_primality_test(num2)
end_time_num2 = time.time()
time_taken_num2 = end_time_num2 - start_time_num2


if is_num1_prime:
    print(" 835335 * 2**39014 + 1 is composite")
else:
    print(" 835335 * 2**39014 + 1 is probable prime")
print(f"Time taken for  835335 * 2**39014 + 1: {time_taken_num1:.2f} seconds")
if is_num2_prime:
    print("835335 * 2**39014 - 1 is composite")
else:
    print("835335 * 2**39014 - 1 is probable prime")
print(f"Time taken for 835335 * 2**39014 - 1: {time_taken_num2:.2f} seconds")

