#!/usr/bin/python3
import os
import getpass
import requests
import datetime
import random
import argparse
import subprocess
import utils as UTILS

session = requests.Session()

# 从port.txt中读取端口号
def getPort():
    if os.path.exists('port.txt'):
        with open('port.txt', 'r') as f:
            return f.read().strip()
    else:
        return '9002'

# 从serverdir.txt中读取端口号
def getServerDir():
    if os.path.exists('serverdir.txt'):
        with open('serverdir.txt', 'r') as f:
            return f.read().strip()
    else:
        return 'ctf_server'

HOST = f'http://localhost:{getPort()}'

# 登录
def login():
    endpoint = '/api/account/login'
    url = HOST + endpoint
    if os.path.exists('.account'):
        with open('.account', 'r') as f:
            lines = f.readlines()
            username = lines[0].strip()
            password = lines[1].strip()
    else:
        cmd = f'''grep GZCTF_ADMIN_PASSWORD ../{getServerDir()}/compose.yml|cut -d '"' -f 2|cut -d '=' -f 2'''
        password = subprocess.check_output(cmd, shell = True, text = True).strip()
        if password:
            username = 'Admin'
        else:
            username = input('username: ')
            password = getpass.getpass('password: ')
    data = {
        'userName': username,
        'password': password,
    }
    resp = session.post(url, json = data)
    assert resp.status_code == 200, 'login failed'

# 获取所有比赛
def getAllGames() -> list[dict]:
    endpoint = '/api/edit/games?count=100&skip=0'
    url = HOST + endpoint
    resp = session.get(url)
    return resp.json()['data']

# 新增比赛
def newGame(title: str) -> dict:
    endpoint = '/api/edit/games'
    url = HOST + endpoint
    utcnow = datetime.datetime.now(datetime.timezone.utc)
    end = utcnow + datetime.timedelta(days = 365*10) # 10年有效期
    data = {
        'title': title,
        'start': utcnow.isoformat(),
        'end': end.isoformat(),
    }
    resp = session.post(url, json = data)
    return resp.json()

def setupGroups() -> list[str]:
    print('请输入复制后所有比赛的分组，例如：23网安1 23网安2 其他，多个分组用空格隔开。')
    print('直接回车则不分组')
    groups = input('请输入：').strip().split()
    groups = [group for group in groups if group.strip()]
    return groups

# 配置比赛
def setupGame(gameInfo: dict, groups: list[str]):
    gameId = gameInfo['id']
    endpoint = f'/api/edit/games/{gameId}'
    url = HOST + endpoint
    gameInfo.update({
        'hidden': False, # 显示
        'acceptWithoutReview': True, # 不需要审批进入比赛
        'teamMemberCountLimit': 1, # 只能单人组队
        'containerCountLimit': 1, # 只能开一个容器
        'practiceMode': True, # 比赛后可以练习
        'bloodBonus': 31477770, # 一二三血加成: 3%、2%、1%
    })
    # 分组
    if groups:
        gameInfo['organizations'] = groups
    resp = session.put(url, json = gameInfo)
    assert resp.status_code == 200, 'setup game failed'

# 为某个比赛添加题目
def addChallengeForGame(gameId: int, title: str, tag, challengeType) -> dict:
    endpoint = f'/api/edit/games/{gameId}/challenges'
    url = HOST + endpoint
    data = {
        'title': title,
        'tag': tag,
        'type': challengeType,
    }
    resp = session.post(url, json = data)
    return resp.json()

# 编辑某个题目
def editChallengeForGame(gameId: int, info: dict, config: dict):
    image = config.get('image', None)
    if image is not None:
        info['containerImage'] = image
    desc = config.get('desc', None)
    if desc is not None:
        info['content'] = desc
    memory = config.get('memory', None)
    if memory is not None:
        info['memoryLimit'] = memory
    challengeId = info['id']
    endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}'
    url = HOST + endpoint
    resp = session.put(url, json = info)
    assert resp.status_code == 200
    return resp.json()

# 开启某个题目
def enableChallengeForGame(gameId: int, info: dict):
    challengeId = info['id']
    endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}'
    url = HOST + endpoint
    resp = session.put(url, json = {'isEnabled': True})
    assert resp.status_code == 200

# 添加所有题目
def addAll():
    games = UTILS.readGames('scripts/files/games.yml')
    groups = setupGroups()
    for game in games:
        name = game['name']
        print(f'添加比赛: {name}')
        gameInfo = newGame(name)
        setupGame(gameInfo, groups)
        gameId = gameInfo['id']

        gameDir = game.get('dir', None)
        problems = []
        if gameDir:
            problems.extend(UTILS.getProblemsForDir(gameDir))
        problemDirs = game.get('problem_dirs', None)
        if problemDirs:
            for problemDir in problemDirs:
                problems.append(UTILS.getProblemForDir(problemDir))

        for problem in problems:
            title = problem['name']
            tag = problem.get('tag', 'Web')
            problemType = problem.get('type', 'DynamicContainer')
            print(f'添加题目: {title}')
            info = addChallengeForGame(gameId, title, tag, problemType)
            info = editChallengeForGame(gameId, info, problem)
            enableChallengeForGame(gameId, info)

# 删除一个比赛
def deleteGame(gameId: str):
    endpoint = f'/api/edit/games/{gameId}'
    url = HOST + endpoint
    resp = session.delete(url)
    # 忽略删除失败的
    # assert resp.status_code == 200, f'delete game failed: {gameId}'

# 清空所有比赛
def clearAll():
    games = getAllGames()
    for game in games:
        gameId = game['id']
        deleteGame(gameId)

# 平台全局配置
def setupGlobalConfig():
    endpoint = '/api/admin/config'
    url = HOST + endpoint
    resp = session.get(url)
    assert resp.status_code == 200, 'get global config failed'
    config = resp.json()
    config['containerPolicy']['autoDestroyOnLimitReached'] = True
    session.put(url, json = config)
    assert resp.status_code == 200, 'setup global config failed'

def main():
    parser = argparse.ArgumentParser(description = '题库管理器')
    parser.add_argument('--clear', '-c', action = 'store_true',
                        default = True, help = '是否清除所有题库')
    args = parser.parse_args()

    print('登录中...')
    login()
    print('登录成功')

    if args.clear:
        clearAll()
    addAll()
    print('全局配置')
    setupGlobalConfig()
    print('配置完成')

main()
