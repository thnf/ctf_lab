import random

def genRandomFlag(len = 32):
    return ''.join([chr(random.randint(97, 122)) for i in range(len)])

def caesarVariation(plaintext):
    k = random.randint(5, 20)
    ciphertext = []
    for i in plaintext:
        ciphertext.append(chr(ord(i)-k))
        k+=1
    return ''.join(ciphertext)
