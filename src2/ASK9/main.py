def trial_division(n):
    L = []  
    while n % 2 == 0:
        L.append(2)
        n //= 2

    f = 3
    while f * f <= n:
        if n % f == 0:
            L.append(f)
            n //= f
        else:
            f += 2
    if n != 1:
        L.append(n)

    return L

n1 = 2**62 -1
n2 = 2**102 -1

factors1 = trial_division(n1)
factors2 = trial_division(n2)

print(f"factors of 2**62 -1: {n1} are: {factors1}")
print(f"factors of 2**102 -1: {n2} are: {factors2}")
