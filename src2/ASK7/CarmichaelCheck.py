import sympy


def korselt_criteria(n):
    prime_factors = sympy.primefactors(n)
    for p in prime_factors:
        if (n - 1) % (p - 1) != 0:
            return False
    return True

def is_carmichael(n):
    return korselt_criteria(n)



number1 = 6553130926752006031481761
number2 = 9999109081
number3 = 324898923944
number4 = 727435915538863697578789698722401

result1 = is_carmichael(number1)
result2 = is_carmichael(number2)
result3 = is_carmichael(number3)
result4 = is_carmichael(number4)
if result1:
    print(f"{number1} is a Carmichael number.")
else:
    print(f"{number1} is not a Carmichael number.")

if result2:
    print(f"{number2} is a Carmichael number.")
else:
    print(f"{number2} is not a Carmichael number.")

if result3:
    print(f"{number3} is a Carmichael number.")
else:
    print(f"{number3} is not a Carmichael number.")

if result4:
    print(f"{number4} is a Carmichael number.")
else:
    print(f"{number4} is not a Carmichael number.")



