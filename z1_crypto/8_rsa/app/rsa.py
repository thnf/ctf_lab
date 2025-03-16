import random
import gmpy2
from Crypto.Util.number import getPrime
import datetime
import random
import string

def encrypt():
    # 生成1024位的素数p和q,且符合RSA-2048安全标准
    while True:
        p = getPrime(1024)
        q = getPrime(1024)
        if p != q:
            break

    # e与65537互素并且e的逆元存在
    e = getPrime(16)
    while True:
        if 65537 % e == 0 and inverse(e, phi) is not None:
            e = getPrime(16)
        else:
            break

    # 计算n和phi(n)
    n = p * q
    phi_n = (p - 1) * (q - 1)

    # 计算私钥d
    d = gmpy2.invert(e, phi_n)

    # 计算txn_dp和txn_dq
    txn_dp = d % (p - 1)
    txn_dq = d % (q - 1)

    # 随机生成明文
    # 生成随机交易时间
    start_date = datetime.datetime(2024, 1, 1)
    end_date = datetime.datetime(2025, 2, 23)
    random_time = start_date + (end_date - start_date) * random.random()
    transaction_time = random_time.strftime("%Y-%m-%d %H:%M:%S")

    # 随机选择交易类型
    transaction_types = ["DEPOSIT", "WITHDRAWAL", "TRANSFER", "PAYMENT"]
    transaction_type = random.choice(transaction_types)

    # 生成随机交易金额
    transaction_amount = round(random.uniform(3000, 100000), 2)

    # 生成随机交易对方账户信息
    transaction_account = ''.join(random.choices('0123456789', k=6))

    # 生成随机交易流水号
    transaction_id = ''.join(random.choices('0123456789', k=16))

    # 组合明文
    plaintext = f"{transaction_time},{transaction_type},{transaction_amount},{transaction_account},{transaction_id}"
    # plaintext = "2025-03-16 14:30:05,DEPOSIT,1000.50,123456,202503161430050001"
    plaintext_int = int.from_bytes(plaintext.encode(), 'big')
    # 加密明文得到C
    #需要注意的是，在代码里使用了 gmpy2 库进行大整数运算，当 plaintext_int 、 e 和 n 的值非常大时， pow() 函数会借助 gmpy2 库的底层实现，
    # 这时 C 实际上是 gmpy2.mpz 类型，它属于 gmpy2 库对大整数的封装类型，不过它在很多操作上和 Python 内置的 int 类型表现一致。
    C = pow(plaintext_int, e, n)

    # 随机生成A，长度和示例相同
    A = int(''.join(random.choices('123456789', k=72)))

    # 随机生成B，长度和示例相同
    B = ''.join(random.choices(string.ascii_lowercase, k=6))

    fake_e=65537

    return plaintext, p, q, A, B, fake_e, txn_dp, txn_dq, C

def decrypt(p, q, txn_dp, txn_dq, C):
    #通过d解密得到明文，并还原为字符串
    #plaintext_int = pow(C, d, n)
    #print("plaintext_int:", plaintext_int)

    #通过txn_dp和txn_dq还原明文
    I = gmpy2.invert(q,p)
    mp = pow(C,txn_dp,p)
    mq = pow(C,txn_dq,q)               #求幂取模运算
    plaintext_int = (((mp-mq)*I)%p)*q+mq       #求明文公式

    # 将 mpz 类型转换为 int 类型
    plaintext_int = int(plaintext_int)
    return plaintext_int.to_bytes((plaintext_int.bit_length() + 7) // 8, 'big').decode()

if __name__ == '__main__':
    plaintext, p, q, A, B, fake_e, txn_dp, txn_dq, C = encrypt()
    print("plaintext:", plaintext)
    print("p:", p)
    print("q:", q)
    print("A:", A)
    print("B:", B)
    print("fake_e:", fake_e)
    print("txn_dp:", txn_dp)
    print("txn_dq:", txn_dq)
    print("C:", C)
    decrypted_plaintext = decrypt(p, q, txn_dp, txn_dq, C)
    print("decrypted_plaintext:", decrypted_plaintext)
