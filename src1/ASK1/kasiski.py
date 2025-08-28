import math
from collections import Counter
import string

def kasiki(ciphertext):
    counts = []
    keyIndices = []
    matches = []
    keys = []
    gcfs = []
    keyPred = 0
    for i in range(2, 10, 1):
        for j in range(len(ciphertext)-i+1):
            pattern = [ciphertext[n] for n in range(j, j+i, 1)]
            keys.append(pattern)
            keyIndices.append(j)
            count = 0

        
            for k in range(j, len(ciphertext)-len(pattern), 1):
                if pattern == list(ciphertext[k+1:k+len(pattern)+1]):
                    count += 1
                    matches.append(1+abs(k-j))
                    counts.append(pattern)
    for m in range(len(matches)):
        if (m==1):
            print("storing gcds",i)
        for n in range(len(matches)-m-1):
            factor = math.gcd(matches[m], matches[m+n+1])
            if matches[m] != matches[m+n+1] and factor != 1:
                gcfs.append(math.gcd(matches[m], matches[m+n+1]))
    
    

    unique_gcfs = set(gcfs)
    sorted_gcfs = sorted(unique_gcfs, key=gcfs.count, reverse=True)
    top_3 = [(value, gcfs.count(value)) for value in sorted_gcfs[:3]]
    print("our top 3 key cand: ",top_3)
    keyPred=top_3[0]
    return keyPred

def vigenere_decrypt(ciphertext, key):
    plaintext = ''
    for i, c in enumerate(ciphertext):
        shift = ord(key[i % len(key)].upper()) - ord('A')
        if c.isalpha():
            if c.isupper():
                plaintext += chr((ord(c) - shift - ord('A')) % 26 + ord('A'))
            else:
                plaintext += chr((ord(c) - shift - ord('a')) % 26 + ord('a'))
        else:
            plaintext += c
    return plaintext


def find_vigenere_key(ciphertext, key_length):
    key = ''
    for i in range(key_length):
        segment = ciphertext[i::key_length]
        # Perform frequency analysis on the segment
        segment_freq = Counter(segment)
        # Sort the frequencies in descending order
        sorted_freq = sorted(segment_freq.items(), key=lambda x: x[1], reverse=True)
        # Assuming the most frequent letter corresponds to 'E' in plaintext
        most_common_letter = sorted_freq[0][0]
        # Calculate the shift to decrypt this letter
        shift = (ord(most_common_letter.upper()) - ord('E')) % 26
        # Find the corresponding letter in the key
        key_letter = chr((shift - ord('A')) % 26 + ord('A'))
        key += key_letter
    return key


