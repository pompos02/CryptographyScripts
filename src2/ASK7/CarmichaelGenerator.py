from sympy import divisors, isprime, prod
from itertools import combinations


def product_mod(arr, mod):
    prod = 1
    for k in arr:
        prod = (prod * k) % mod
    return prod

def lambda_primes(L):
    primes_list = []
    for d in divisors(L):
        p = d + 1  
        if p > 2 and isprime(p) and L % (p - 1) == 0 and L % p != 0:
            primes_list.append(p)
    
    return primes_list


def carmichael_generator(L):  
    P = lambda_primes(L)
    B = product_mod(P, L)
    T = prod(P)
    for k in range(1, len(P) - 2):
        for comb in combinations(P, k):
            if product_mod(comb, L) == B:
                S = prod(comb)
                if T != S:
                    return (T // S)


L =7200  
print("Big Carmichael number:")
print(carmichael_generator(L))

