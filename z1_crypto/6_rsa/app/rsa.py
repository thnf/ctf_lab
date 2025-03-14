import random
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from Crypto.Util.number import getPrime, inverse

def generate_rsa_key(key_size):
    # 生成 RSA 私钥
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=key_size,
        backend=default_backend()
    )
    # 从私钥中提取公钥
    public_key = private_key.public_key()
    # 获取 p 和 q（需要使用底层的 _backend 来获取）
    p = private_key.private_numbers().p
    q = private_key.private_numbers().q
    e = public_key.public_numbers().e
    d = private_key.private_numbers().d
    return p, q, e, d

def encrypt():
    # 生成 2048 位的 RSA 密钥对
    p_2048, q_2048, e_2048, d_2048 = generate_rsa_key(2048)
    phi = (p_2048 - 1) * (q_2048 - 1)

    # e与e_2048互素并且e的逆元存在
    e = getPrime(16)
    while True:
        if e_2048 % e == 0 and inverse(e, phi) is not None:
            e = getPrime(16)
        else:
            break

    # 随机生成一个数，1024位的
    plaintext = random.getrandbits(1024)
    # 加密
    n = p_2048 * q_2048
    ciphertext1 = pow(plaintext, e_2048, n)
    ciphertext2 = pow(plaintext, e, n)

    return plaintext, ciphertext1, ciphertext2, n, e_2048, e

if __name__ == "__main__":
    print('\n'.join(map(str, encrypt())))
