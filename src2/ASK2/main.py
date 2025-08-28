def power_mod(B, E, M):
    result = 1
    while E > 0:
        if E % 2 == 1:
            result = (result * B) % M
        E = E // 2
        B = (B ** 2) % M
    return result

base = 5
exponent = 77
modulus = 19    


result = power_mod(base, exponent, modulus)

print(f"The result of 5^77 mod 19 is: {result}")

