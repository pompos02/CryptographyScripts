symbol_to_bits_array = {
    'A': 0b00000, 'N': 0b01101, 'B': 0b00001, 'O': 0b01110, 'C': 0b00010, 'P': 0b01111,
    'D': 0b00011, 'Q': 0b10000, 'E': 0b00100, 'R': 0b10001, 'F': 0b00101, 'S': 0b10010,
    'G': 0b00110, 'T': 0b10011, 'H': 0b00111, 'U': 0b10100, 'I': 0b01000, 'V': 0b10101,
    'J': 0b01001, 'W': 0b10110, 'K': 0b01010, 'X': 0b10111, 'L': 0b01011, 'Y': 0b11000,
    'M': 0b01100, 'Z': 0b11001, '.': 0b11010, '!': 0b11011, '?': 0b11100, '(': 0b11101,
    ')': 0b11110, '-': 0b11111
}

bits_to_symbol_array = {v: k for k, v in symbol_to_bits_array.items()}

def decode_to_5bit(encoded_string):
    padded_encoded_string = encoded_string.ljust((len(encoded_string) + 4) // 5 * 5, '0')
    decoded_chars = [
        bits_to_symbol_array[int(padded_encoded_string[i:i+5], 2)]
        for i in range(0, len(padded_encoded_string), 5)
    ]
    return ''.join(decoded_chars)

def generate_S(seed):
    seedlen = len(seed)
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + ord(seed[i % seedlen])) % 256
        S[i], S[j] = S[j], S[i]
    return S

def generate_keystream(S, length):
    i = j = 0
    key = []
    for _ in range(length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        key.append(S[(S[i] + S[j]) % 256])
    return key

def to_5_bit_binary(num):
    return format(num, '05b')

def rc4(plaintext, keystream):
    cipher_bits = []
    for i, char in enumerate(plaintext):
        char_bits = to_5_bit_binary(symbol_to_bits_array[char])
        keystream_bits = to_5_bit_binary(keystream[i] )  # Ensure keystream is in 5-bit range
        xor_result = ''.join(str(int(a) ^ int(b)) for a, b in zip(char_bits, keystream_bits))
        cipher_bits.append(xor_result)
    return cipher_bits

seed = "HOUSE"
plaintext = "MISTAKESAREASSERIOUSTHERESULTSTHEYCAUSE"

print("Original Text:", plaintext)

S = generate_S(seed)
keystream = generate_keystream(S, len(plaintext))

cipher_bits = rc4(plaintext, keystream)
encoded_string = ''.join(cipher_bits)
encrypted_text = decode_to_5bit(encoded_string)
print("Encrypted Text:", encrypted_text)

decrypted_bits = rc4(encrypted_text, keystream)
encoded_string = ''.join(decrypted_bits)
decrypted_text = decode_to_5bit(encoded_string)
print("Decrypted Text:", decrypted_text)
