import lfsr 

initial_seed = [1, 0, 0, 0, 1, 0, 1, 0, 0, 1]
feedback_polynomial = [0, 0, 0, 0, 0, 1, 1, 0, 1, 1]


encrypted_message = 'i!))aiszwykqnfcyc!?secnncvch'

keystream = lfsr.lfsr(initial_seed, feedback_polynomial, len(encrypted_message) * 5, 1)
binary_message = lfsr.text_enc(encrypted_message)
    
decrypted_message = lfsr.string_xor(binary_message, lfsr.list_to_string(keystream))

print("Decrypted Message:", lfsr.text_dec(decrypted_message))