import random
import math

# 随机生成明文
# 长度默认为32个字符，全小写字母，前面加上text
def genPlainText(len = 32):
    randomStr = ''.join([chr(random.randint(97, 122)) for i in range(len)])
    return f'text{randomStr}'

# 生成一个2x2的可逆矩阵，它的行列式与26互素
def genInvertibleMatrix():
    while True:
        # 生成2x2矩阵的四个元素
        a = random.randint(1, 25)
        b = random.randint(1, 25)
        c = random.randint(1, 25)
        d = random.randint(1, 25)
        # 计算行列式
        determinant = a * d - b * c
        # 检查行列式是否与26互素
        if math.gcd(determinant, 26) == 1:
            return [[a, b], [c, d]]

# 把m个连续的明文字母代换成m个连续的密文字母
# plaintext: 明文
# matrix: 加密矩阵
# m: 连续的字母数
def hillEncrypt(plaintext, matrix):
    length = len(plaintext)
    m = len(matrix)
    # 将明文转换为数字列表
    plaintext = [ord(i)-97 for i in plaintext]
    # 将明文列表填充到m的倍数
    left = len(plaintext)%m
    if left != 0:
        plaintext.extend([0]*(m-left))
    plaintext = [plaintext[i:i+m] for i in range(0, len(plaintext), m)]
    # 加密
    ciphertext = []
    for part in plaintext:
        for i in range(m):
            sum = 0
            for j in range(m):
                sum += part[j]*matrix[j][i]
            ciphertext.append(sum%26)
    # 将密文列表转换为字符串
    return ''.join([chr(i+97) for i in ciphertext])

# 求一个矩阵的逆矩阵
# matrix: 加密矩阵
def matrixInverse(matrix):
    determinant = matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]
    # 求行列式的逆元
    inverse = determinant%26
    for i in range(26):
        if determinant*i%26 == 1:
            inverse = i
            break
    return [[(matrix[1][1]*inverse)%26, (-matrix[0][1]*inverse)%26],
            [(-matrix[1][0]*inverse)%26, (matrix[0][0]*inverse)%26]]

def hillDecrypt(ciphertext, matrix):
    inverse = matrixInverse(matrix)
    return hillEncrypt(ciphertext, inverse)

if __name__ == '__main__':
    matrix = genInvertibleMatrix()
    plaintext = genPlainText()
    ciphertext = hillEncrypt(plaintext, matrix)
    print(plaintext)
    print(matrix)
    print(ciphertext)
    print(hillDecrypt(ciphertext, matrix))
    #matrix = [[9, 10], [1, 25]]
    #print(hillDecrypt('tesdriwipxdaralldajbnoyoncwgwcuapbzb', matrix))
