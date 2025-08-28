def power_mod(B, E, M):
    result = 1
    while E > 0:
        if E % 2 == 1:
            result = (result * B) % M
        E = E // 2
        B = (B ** 2) % M
    return result

g = 3
p = 101
a = 77
b = 91

# public keys
Yiannis_public_key = power_mod(g, a, p)
Kostas_public_key = power_mod(g, b, p)

# shared keys
Yiannis_shared_key = power_mod(Kostas_public_key, a, p)
Kostas_shared_key = power_mod(Yiannis_public_key, b, p)

print(f"Yiannis's Public Key: {Yiannis_public_key}")
print(f"Kostas's Public Key: {Kostas_public_key}")
print(f"Yiannis's Shared Key: {Yiannis_shared_key}")
print(f"Kostas's Shared Key: {Kostas_shared_key}")
