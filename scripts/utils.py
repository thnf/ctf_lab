import os
import re
import yaml
import secrets
import string

# 获取某个题目目录对应的容器镜像tag
def getImageTag(dirpath: str):
    dirpath = os.path.abspath(dirpath)
    head, part2 = os.path.split(dirpath)
    if not isProblemStart(part2): return part2
    head, part1 = os.path.split(head)
    if not isProblemStart(part1): return part2
    return f'{part1}_{part2}'

# 获取题目忽略列表
def getProjectIgnoreList(dirpath: str):
    filename = os.path.join(dirpath, '.problemignore')
    if not os.path.exists(filename):
        return []
    with open(filename) as f:
        return [line.strip() for line in f.readlines()]

# 获取某个目录对应的题目信息
def getProblemForDir(path: str):
    head, name = os.path.split(path)
    configPath = os.path.join(path, 'problem.yml')
    info = {
        'name': name,
    }
    if os.path.exists(configPath):
        try:
            with open(configPath, 'r') as file:
                data = yaml.safe_load(file)
        except yaml.YAMLError as e:
            assert False, f"YAML解析错误{ymlPath}：{e}"
        info.update(data)
    problemType = info.get('type', 'DynamicContainer')
    if problemType == 'DynamicContainer':
        info['image'] = getImageTag(path)
    return info

# 获取某个目录下的所有题目
def getProblemsForDir(dirpath: str, checkStart = True):
    ignoreList = getProjectIgnoreList(dirpath)
    ret = []
    for item in os.listdir(dirpath):
        if checkStart and not isProblemStart(item):
            continue
        path = os.path.join(dirpath, item)
        if not os.path.isdir(path):
            continue
        if item in ignoreList:
            continue
        info = getProblemForDir(path)
        ret.append(info)
    ret.sort(key = lambda x: x['name'])
    return ret

pattern = re.compile(r'(\d|[a-z]\d)_')
# 判断name是否是以"数字_"开头或"字母_"开头
def isProblemStart(name: str):
    return pattern.match(name)

# 读取比赛列表
def readGames(ymlPath: str):
    try:
        with open(ymlPath, 'r') as file:
            data = yaml.safe_load(file)
    except yaml.YAMLError as e:
        assert False, f"YAML解析错误{ymlPath}：{e}"
    games = data.get('games', None)
    assert games is not None, 'yml文件中没找到games配置'
    return games

def count2str(count: int) -> str:
    assert count < 100
    if count < 10: return str(count)
    part1 = chr(ord('a') + count // 10 - 1)
    part2 = count % 10
    return f'{part1}{part2}'

def generatePassword(withSpecial = False):
    # 定义各类字符
    digits = string.digits
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    special = '!@#$%&*()?'

    # 从每类字符中随机选择所需数量的字符
    password_digits = [secrets.choice(digits) for _ in range(8)]
    password_lower = [secrets.choice(lowercase) for _ in range(8)]
    password_upper = [secrets.choice(uppercase) for _ in range(8)]

    # 合并所有字符
    password = password_digits + password_lower + password_upper
    if withSpecial:
        password_special = [secrets.choice(special) for _ in range(3)]
        password += password_special

    # 打乱字符顺序
    secrets.SystemRandom().shuffle(password)

    # 转换为字符串
    return ''.join(password)
