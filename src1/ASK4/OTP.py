import random

def generate_random_key(length):
    return ''.join(random.choice('01') for _ in range(length))

def encrypt_with_otp(encoded_string):
    key = generate_random_key(len(encoded_string))
    
    encrypted_string = ''.join(str(int(encoded_bit) ^ int(key_bit)) for encoded_bit, key_bit in zip(encoded_string, key))
    
    return encrypted_string, key

def decrypt_with_otp(encrypted_string, key):
    decrypted_string = ''.join(str(int(encrypted_bit) ^ int(key_bit)) for encrypted_bit, key_bit in zip(encrypted_string, key))
    
    return decrypted_string