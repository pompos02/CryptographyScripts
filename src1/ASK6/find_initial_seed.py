# Define the feedback polynomial
import lfsr

feedback_polynomial = [0, 0, 0, 0, 0, 1, 1, 0, 1, 1]


message = 'ab'
count=0
# Iterate through all possible initial seeds (binary numbers from 0 to 2^10 - 1)
for seed_int in range(2 ** 10):
    count=count+1
    # Convert the integer seed to a binary list
    seed = [int(x) for x in format(seed_int, '010b')]


    keystream = lfsr.lfsr(seed, feedback_polynomial, len(message) * 5, 1)

    encoded_message = lfsr.string_xor(lfsr.text_enc(message), lfsr.list_to_string(keystream))

    decoded_message = lfsr.text_dec(encoded_message)

    if decoded_message == 'sq':
        print("number of interations: ",count)
        print("Initial Seed:", seed)
        break
