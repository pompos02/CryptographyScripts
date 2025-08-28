
N = 899
e = 839
s = 301
m = 3


result = pow(s, e, N)


print(f"Computed message (m'): {result}")
print(f"Original message (m): {m}")

if result == m:
    print("The digital signature is correct.")
else:
    print("The digital signature is incorrect.")
