import getpass
import requests
import datetime
import random
from . import utils as UTILS

HOST = 'http://138.159.246.128'

session = requests.Session()

# 登录
def login():
    endpoint = '/api/account/login'
    url = HOST + endpoint
    username = input('username: ')
    password = getpass.getpass('password: ')
    data = {
        'userName': username,
        'password': password,
    }
    resp = session.post(url, json = data)
    assert resp.status_code == 200, 'login failed'

# 新增比赛
def newGame(title: str) -> dict:
    endpoint = '/api/edit/games'
    url = HOST + endpoint
    utcnow = datetime.datetime.utcnow()
    end = utcnow + datetime.timedelta(days = 365)
    data = {
        'title': title,
        'start': utcnow.isoformat(),
        'end': end.isoformat(),
    }
    resp = session.post(url, json = data)
    return resp.json()

# 配置比赛
def setupGame(gameInfo: dict):
    gameId = gameInfo['id']
    endpoint = f'/api/edit/games/{gameId}'
    url = HOST + endpoint
    gameInfo.update({
        'hidden': False, # 显示
        'acceptWithoutReview': False, # 不需要审批进入比赛
        'teamMemberCountLimit': 1, # 只能单人组队
        'containerCountLimit': 1, # 只能开一个容器
        'practiceMode': True, # 比赛后可以练习
        'bloodBonus': 31477770, # 一二三血加成: 3%、2%、1%
    })
    resp = session.put(url, json = gameInfo)
    assert resp.status_code == 200, 'setup game failed'

# 为某个比赛添加题目
def addChallengeForGame(gameId: int, title: str, tag = 'Web', type = 'DynamicContainer') -> dict:
    endpoint = f'/api/edit/games/{gameId}/challenges'
    url = HOST + endpoint
    data = {
        'title': title,
        'tag': tag,
        'type': type,
    }
    resp = session.post(url, json = data)
    return resp.json()

# 编辑某个题目
def editChallengeForGame(info: dict, gameId: int):
    info['isEnabled'] = True
    image = info.get('image', None)
    if image is not None:
        info['containerImage'] = image
    desc = info.get('desc', None)
    if desc is not None:
        info['content'] = desc
    memory = info.get('memory', None)
    if memory is not None:
        info['memoryLimit'] = memory
    challengeId = info['id']
    endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}'
    url = HOST + endpoint
    resp = session.put(url, json = info)
    assert resp.status_code == 200

def count2str(count: int) -> str:
    assert count < 100
    if count < 10: return str(count)
    part1 = chr(ord('a') + count // 10 - 1)
    part2 = count % 10
    return f'{part1}{part2}'

def main():
    print('登录中...')
    login()

main()
