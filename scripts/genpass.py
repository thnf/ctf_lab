import secrets
import string

def generate_password():
    # 定义各类字符
    digits = string.digits
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    special = '!@#$%&*()?'

    # 从每类字符中随机选择所需数量的字符
    password_digits = [secrets.choice(digits) for _ in range(8)]
    password_lower = [secrets.choice(lowercase) for _ in range(8)]
    password_upper = [secrets.choice(uppercase) for _ in range(8)]
    password_special = [secrets.choice(special) for _ in range(2)]

    # 合并所有字符
    password = password_digits + password_lower + password_upper + password_special

    # 打乱字符顺序
    secrets.SystemRandom().shuffle(password)

    # 转换为字符串
    return ''.join(password)

# 生成并打印密码
if __name__ == "__main__":
    for i in range(9):
        password = generate_password()
        print(password)
