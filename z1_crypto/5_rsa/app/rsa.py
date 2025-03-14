import random
from Crypto.Util.number import getPrime, inverse

# 生成两个随机的素数 p 和 q
def generate_primes(bit_size):
    p = getPrime(bit_size)
    q = getPrime(bit_size)
    while p == q:
        q = getPrime(bit_size)
    return p, q

# 生成 RSA 密钥对
def generate_keypair(bit_size):
    p, q = generate_primes(bit_size)
    n = p * q
    phi_n = (p - 1) * (q - 1)

    # 选择一个合适的 e，通常选择 65537
    e = 65537
    while True:
        if inverse(e, phi_n) is not None:
            break
        e = getPrime(16)

    # 计算 d，d 是 e 模 phi(n) 的逆元
    d = inverse(e, phi_n)

    # 检查 d 是否满足安全性要求（抵抗 Wiener 攻击）
    while d < n ** (1 / 4):
        p, q = generate_primes(bit_size)
        n = p * q
        phi_n = (p - 1) * (q - 1)
        e = 65537
        while True:
            if inverse(e, phi_n) is not None:
                break
            e = getPrime(16)
        d = inverse(e, phi_n)

    public_key = (n, e)
    private_key = (n, d)
    return public_key, private_key

# RSA 加密
def encrypt(plaintext, public_key):
    n, e = public_key
    return [pow(ord(char), e, n) for char in plaintext]

# RSA 解密
def decrypt(ciphertext, private_key):
    n, d = private_key
    return ''.join([chr(pow(char, d, n)) for char in ciphertext])

if __name__ == "__main__":
    # 选择密钥的位数，通常建议至少 2048 位以保证安全性
    bit_size = 20
    public_key, private_key = generate_keypair(bit_size)

    # 要加密的明文
    message = 'flag{skdlfjsldjfoi---34dfsd-sdfsde}'
    print(f"原始明文: {message}")

    # 加密
    ciphertext = encrypt(message, public_key)
    print(f"加密后的密文: {ciphertext}")

    # 解密
    decrypted_message = decrypt(ciphertext, private_key)
    print(f"解密后的明文: {decrypted_message}")
