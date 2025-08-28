import random
from math import gcd

def pollards(N):
    def F(X):
        return (X**2 + 1) % N

    X = random.randint(2, N-1)
    Y = X
    for _ in range(1, N+1):
        X = F(X)
        Y = F(F(Y))
        factor = gcd(abs(X - Y), N)

        if 1 < factor < N:
            return factor

    return "Failed to find a factor"


N = 2**257 - 1  

result = pollards(N)
print(f"A  factor of {N} is {result}")
