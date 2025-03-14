import random
import math

# 判断一个数是否为素数
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# 生成随机的4-6位的素数
def generate_prime():
    while True:
        num = random.randint(10**3, 10**6)
        if is_prime(num):
            return num

# 生成随机的e，满足e与phi互素
def generate_e(phi):
    while True:
        e = random.randint(2, phi - 1)
        if math.gcd(e, phi) == 1:
            return e

# 明文每个字符的ascii码进行加密
def encrypt(text, e, n):
    return [pow(ord(char), e, n) for char in text]

# 生成题目
def generate_problem(text):
    p = generate_prime()
    q = generate_prime()
    n = p * q
    phi = (p - 1) * (q - 1)
    e = generate_e(phi)
    ciphertext = encrypt(text, e, n)
    return (p, q, n, phi, e, ciphertext)
