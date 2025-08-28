import encode_decode
import OTP

input_string = "TESTING-(MY)-CODE!"
encoded_result = encode_decode.encode_to_5bit(input_string)
encrypted_result, key = OTP.encrypt_with_otp(encoded_result)
encoded_result_ascii=encode_decode.decode_from_5bit(encrypted_result)
print(f"Original string: {input_string}")
print(f"Encoded Original string: {encoded_result}")
print(f"Encrypted String: {encrypted_result}")
print(f"Encoded encrypted string: {encoded_result_ascii}")

decrypted_result = OTP.decrypt_with_otp(encrypted_result, key)
decoded_result = encode_decode.decode_from_5bit(decrypted_result)
print(f"Decrypted string: {decrypted_result}")
print(f"Decoded decrypted string: {decoded_result}")