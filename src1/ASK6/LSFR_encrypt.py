
#THIS WAS DIFINED FOR TROUBLESHOOTING PURPOSE 

import lfsr

initial_seed = [1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1]
feedback_polynomial = [0, 0, 0, 0, 0, 1, 1, 0, 1, 1]


message = 'ab'

binary_message = lfsr.text_enc(message)

keystream = lfsr.lfsr(initial_seed, feedback_polynomial, len(binary_message), 1)

encoded_message = lfsr.string_xor(binary_message, lfsr.list_to_string(keystream))

print("Encoded Message:", encoded_message)
print(lfsr.text_dec(encoded_message))
