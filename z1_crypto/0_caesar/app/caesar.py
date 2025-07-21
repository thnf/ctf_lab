import random

# step不能超过16
def caesar_encrypt(plaintext, step):
    ciphertext = []
    for i in plaintext:
        ciphertext.append(chr(ord(i)-step))
    return ''.join(ciphertext)

def caesar_decrypt(ciphertext, step):
    plaintext = []
    for i in ciphertext:
        plaintext.append(chr(ord(i)+step))
    return ''.join(plaintext)
