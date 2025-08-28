def encode_message(m):

    m_shift_6 = ((m << 6) | (m >> 10)) & 0xFFFF
    m_shift_10 = ((m << 10) | (m >> 6)) & 0xFFFF
    
    c = m ^ m_shift_6 ^ m_shift_10
    return c

def decode_message(c):
    c_shift_2 = ((c >> 2) | (c << 14)) & 0xFFFF
    c_shift_4 = ((c >> 4) | (c << 12)) & 0xFFFF
    c_shift_12 = ((c >> 12) | (c << 4)) & 0xFFFF
    c_shift_14 = ((c >> 14) | (c << 2)) & 0xFFFF
    m = c ^ c_shift_2 ^ c_shift_4 ^ c_shift_12 ^ c_shift_14
    return m


original_message = 0b1110010110111000 # Original message
encoded_message = encode_message(original_message)
decoded_message = decode_message(encoded_message)

print("Original message:", bin(original_message))
print("Encoded message:", bin(encoded_message))
print("Decoded message:", bin(decoded_message))

if original_message == decoded_message:
    print("Decoding successful. Original message matches decoded message.")
else:
    print("Decoding failed. Original message doesn't match decoded message.")
