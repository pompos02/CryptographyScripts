# Import AES-128 implementations for CBC and ECB modes
from ECB import encrypt_message as encrypt_message_ecb, decrypt_message as decrypt_message_ecb
import os
def count_differing_bits(m1, m2):
    # Convert bytes to integers
    int_m1 = int.from_bytes(m1, byteorder='big')
    int_m2 = int.from_bytes(m2, byteorder='big')

    # XOR the integers to find differing bits
    differing_bits = int_m1 ^ int_m2

    # Count the number of set bits
    count = 0
    while differing_bits:
        count += differing_bits & 1
        differing_bits >>= 1

    return count

def generate_message_pairs(num_pairs, msg_length_bits):
    msg_length_bytes = msg_length_bits // 8
    pairs = []
    for _ in range(num_pairs):
        # Generate two random messages of length msg_length
        m1 = os.urandom(msg_length_bytes)
        m2 = bytearray(m1)
        # Flip one bit in the second message to make them differ
        bit_position = os.urandom(1)[0] % msg_length_bits  # Determine the bit position to flip
        byte_index = bit_position // 8
        bit_offset = bit_position % 8
        m2[byte_index] ^= (1 << bit_offset)
        pairs.append((m1, bytes(m2)))
    return pairs

# Generate 30 pairs of messages differing in only 1 bit
message_pairs = generate_message_pairs(50, 258)  # 258 bits per message for AES-128
differing_bits_counts_original = []
for m1, m2 in message_pairs:
    differing_bits_count = count_differing_bits(m1, m2)
    differing_bits_counts_original.append(differing_bits_count)

for i, (m1, m2) in enumerate(message_pairs):
    print(f"Pair {i + 1}: non encrypted")
    print(f"Pair {i + 1}: Number of differing bits = {differing_bits_counts_original[i]}")




print()
# Print the generated message pairs
average_bit_count=0
key = os.urandom(16)

# Encrypt each message pair using AES-128 in ECB mode
encrypted_message_pairs = []
differing_bits_counts = []
for m1, m2 in message_pairs:
    enc_m1 = encrypt_message_ecb(key, m1)
    enc_m2 = encrypt_message_ecb(key, m2)
    encrypted_message_pairs.append((enc_m1, enc_m2))
    differing_bits_count = count_differing_bits(enc_m1, enc_m2)
    differing_bits_counts.append(differing_bits_count)
    average_bit_count=average_bit_count+differing_bits_count

#
for i, (enc_m1, enc_m2) in enumerate(encrypted_message_pairs):
    print(f"Pair {i + 1} encrypted in ecb mode:")
    print(f"Pair {i + 1}: Number of differing bits = {differing_bits_counts[i]}")
    print()

# Decrypt the encrypted message pairs
decrypted_message_pairs = []
for enc_m1, enc_m2 in encrypted_message_pairs:
    dec_m1 = decrypt_message_ecb(key, enc_m1)
    dec_m2 = decrypt_message_ecb(key, enc_m2)
    decrypted_message_pairs.append((dec_m1, dec_m2))

# Check if all decrypted pairs match the original pairs
all_decrypted_correctly = True
for i, ((dec_m1, dec_m2), (orig_m1, orig_m2)) in enumerate(zip(decrypted_message_pairs, message_pairs)):
    if dec_m1 != orig_m1 or dec_m2 != orig_m2:
        print(f"Decryption error for pair {i + 1}: Decrypted messages do not match original messages.")
        all_decrypted_correctly = False

if all_decrypted_correctly:
    print("All encrypted message pairs decrypted successfully.")

print("The average bitcount is: ",average_bit_count/50)