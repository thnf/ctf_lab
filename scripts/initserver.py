#!/usr/bin/python3

import os
import socket
import utils as UTILS

def readFile(path: str):
    with open(path, 'r') as f:
        return f.read()

def getServerDir():
    name = 'ctf_server'
    if not os.path.exists(os.path.join('..', name)):
        return name
    for i in range(1, 10000):
        newName = f'{name}_{i}'
        if not os.path.exists(os.path.join('..', newName)):
            return newName

# 生成appsettings.json文件
def genAppSettings(serverDir: str, DB_PASSWORD: str, XORKEY: str, ENTRY: str):
    template = readFile('scripts/files/server_configs/appsettings.json')
    content = template.replace('DB_PASSWORD_TODO', DB_PASSWORD) \
                      .replace('XORKEY_TODO', XORKEY) \
                      .replace('ENTRY_TODO', ENTRY)
    with open(os.path.join(serverDir, 'appsettings.json'), 'w') as f:
        f.write(content)

# 生成compose.yml
def genComposeConfig(serverDir: str, ADMIN_PASSWORD: str, DB_PASSWORD: str, PORT: str):
    template = readFile('scripts/files/server_configs/compose.yml')
    content = template.replace('ADMIN_PASSWORD_TODO', ADMIN_PASSWORD) \
                      .replace('DB_PASSWORD_TODO', DB_PASSWORD) \
                      .replace('PORT_TODO', PORT)
    with open(os.path.join(serverDir, 'compose.yml'), 'w') as f:
        f.write(content)
    
    # 保存端口号到port.txt
    with open('port.txt', 'w') as f:
        f.write(PORT)

# 郑老师提出的自动获取IP方案
def getLocalIP():
    ip = ''
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
    except Exception as e:
        pass
    if ip:
        ret = input(f'自动识别到服务器IP是{ip}，确认使用请直接回车，否则输入正确的IP然后回车: ')
        ret = ret.strip()
        if ret:
            ip = ret
    if not ip:
        ip = input('请输入服务器的IP地址:')
    return ip

def main():
    serverName = getServerDir()
    serverDir = os.path.join('..', serverName)
    os.mkdir(serverDir)
    # 保存服务器目录名到serverdir.txt
    with open('serverdir.txt', 'w') as f:
        f.write(serverName)

    DB_PASSWORD = UTILS.generatePassword()
    XORKEY = UTILS.generatePassword()
    ENTRY = getLocalIP()
    PORT = input('您想将CTF平台运行在哪个端口？默认是9001端口，使用默认值请直接回车，否则请输入端口号：').strip()
    if not PORT:
        PORT = '9001'
    ADMIN_PASSWORD = UTILS.generatePassword()
    genAppSettings(serverDir, DB_PASSWORD, XORKEY, ENTRY)
    genComposeConfig(serverDir, ADMIN_PASSWORD, DB_PASSWORD, PORT)
    print(f'''
CTF平台配置初始化完成！
CTF平台配置目录: {os.path.abspath(serverDir)}'
请进入CTF平台配置目录运行命令: docker compose up -d
之后在浏览器访问CTF平台: http://{ENTRY}:{PORT}
管理员账号Admin，密码: {ADMIN_PASSWORD}
若忘记密码，可以在CTF平台配置目录中查看compose.yml文件中的GZCTF_ADMIN_PASSWORD
''')

if __name__ == '__main__':
    main()
