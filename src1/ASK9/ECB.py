from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

def encrypt_message(key, plaintext):

    
    cipher = Cipher(algorithms.AES(key), modes.ECB(), backend=default_backend())

    # Create an encryptor object
    encryptor = cipher.encryptor()

    # Encrypt the padded plaintext
    ciphertext = encryptor.update(plaintext) + encryptor.finalize()

    # Return the encrypted ciphertext
    return ciphertext

def decrypt_message(key, ciphertext):
    # Create an AES cipher object with ECB mode
    cipher = Cipher(algorithms.AES(key), modes.ECB(), backend=default_backend())

    # Create a decryptor object
    decryptor = cipher.decryptor()

    # Decrypt the ciphertext
    decrypted_data = decryptor.update(ciphertext) + decryptor.finalize()


    return decrypted_data
