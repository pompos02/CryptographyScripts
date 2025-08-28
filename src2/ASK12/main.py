from sympy import primefactors, mod_inverse

# Given RSA public key components
N = 11413
e = 19

C = (3203, 909, 3143, 5255, 5343, 3203, 909, 9958, 5278, 5343, 9958, 5278, 4674, 909, 9958, 792,
909, 4132, 3143, 9958, 3203, 5343, 792, 3143, 4443)


p , q = primefactors(N)
print(f"Prime factors of N: p = {p}, q = {q}")


phi_N = (p - 1) * (q - 1)
print(f"φ(N) = {phi_N}")

d = mod_inverse(e, phi_N)
print(f"Private key exponent (d) = {d}")

M = [pow(c, d, N) for c in C]
message = ''.join(chr(m) for m in M)
print(f"Decrypted message: {message}")
