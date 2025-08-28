from sympy import divisors, factor
from sympy.abc import x


def factorize_polynomials(n):
    factors = {}

    # Generate divisors of 2^n - 1
    divs = divisors(2**n - 1)
    print(divs)
    # Factorize x^d - 1 for each divisor d
    for d in divs:
        if d != 1 and d != 2**n - 1:
            factors[d] = factor(x**d - 1)

    return factors


n = 5 
results = factorize_polynomials(n)
print(results)
# Print the factors for each divisor d
for d, factors in results.items():
    print("Factors of x^{} - 1 for d = {}:".format(d, d))
    print(factors)
