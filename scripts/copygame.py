#!/usr/bin/python3
# 该脚本用来复制源平台上的比赛到目标平台
# 源平台和目标平台可以相同，即在当前平台上创建比赛拷贝

import os
import getpass
import requests
import datetime

# 登录
def login():
    session = requests.Session()
    host = input('输入平台地址(如http://192.168.1.101:9001): ')
    endpoint = '/api/account/login'
    url = host + endpoint
    while True:
        username = input('管理员用户名: ')
        password = getpass.getpass('管理员密码（直接输入即可，输入的密码不会回显）: ')
        data = {
            'userName': username,
            'password': password,
        }
        resp = session.post(url, json = data)
        if resp.status_code == 200:
            print('登录成功')
            break
        print('登录失败!请重新登录!')
    return session, host

# 获取所有比赛
def getAllGames(session: requests.Session, host: str) -> list[dict]:
    endpoint = '/api/edit/games?count=100&skip=0'
    url = host + endpoint
    resp = session.get(url)
    return resp.json()['data']

# 获取某个比赛中所有题目
def getAllChallengesFromGame(session: requests.Session, host: str, game: dict) -> list[dict]:
    gameId = game['id']
    endpoint = f'/api/edit/games/{gameId}/challenges'
    url = host + endpoint
    resp = session.get(url)
    return resp.json()

# 获取某个比赛中某个题目的信息
def getChallengeFromGame(session: requests.Session, host: str, game: dict, challengeId: int) -> dict:
    gameId = game['id']
    endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}'
    url = host + endpoint
    resp = session.get(url)
    return resp.json()

# 新增比赛
def newGame(session: requests.Session, host: str, title: str) -> dict:
    endpoint = '/api/edit/games'
    url = host + endpoint
    utcnow = datetime.datetime.now(datetime.timezone.utc)
    start = utcnow
    # 结束时间为365天后
    end = start + datetime.timedelta(days = 365)
    end = end.astimezone(datetime.timezone.utc)
    data = {
        'title': title,
        'start': start.isoformat(),
        'end': end.isoformat(),
    }
    resp = session.post(url, json = data)
    return resp.json()

# 配置比赛
def setupGame(session: requests.Session, host: str, srcGame: dict, dstGame: dict, groups: list[str]):
    gameId = dstGame['id']
    endpoint = f'/api/edit/games/{gameId}'
    url = host + endpoint

    dstGame['hidden'] = True # 隐藏比赛
    KEYS = [
        'summary', 'content', 'acceptWithoutReview', 'writeupRequired',
        'organizations', 'teamMemberCountLimit', 'containerCountLimit',
        'practiceMode', 'writeupNote', 'bloodBonus',
    ]
    for key in KEYS:
        dstGame[key] = srcGame[key]
    
    # 分组
    if groups: # 为空时直接复制原比赛的分组
        if len(groups) == 1 and groups[0] == '-1': # 不分组
            dstGame['organizations'] = []
        else: # 使用输入的分组
            dstGame['organizations'] = groups
    print('分组:', dstGame['organizations'])

    resp = session.put(url, json = dstGame)
    assert resp.status_code == 200, f'setup game failed:\n{resp.text}'

# 为某个比赛添加题目
def copyChallengeForGame(srcSession: requests.Session, srcHost: str, srcChallenge: dict,
                         targetSession: requests.Session, targetHost: str, dstGame: dict):
    gameId = dstGame['id']

    # 创建新比赛
    endpoint = f'/api/edit/games/{gameId}/challenges'
    url = targetHost + endpoint
    data = {
        'title': srcChallenge['title'],
        'tag': srcChallenge['tag'],
        'type': srcChallenge['type'],
    }
    resp = targetSession.post(url, json = data)
    assert resp.status_code == 200, f'create challenge failed:\n{resp.text}'
    targetChallenge = resp.json()

    # 复制
    KEYS = [
        'content', 'hints', 'flagTemplate', 'containerImage',
        'memoryLimit', 'cpuCount', 'storageLimit', 'containerExposePort',
        'enableTrafficCapture', 'originalScore', 'minScoreRate', 'difficulty',
    ]
    for key in KEYS:
        targetChallenge[key] = srcChallenge[key]
    challengeId = targetChallenge['id']
    endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}'
    url = targetHost + endpoint
    resp = targetSession.put(url, json = targetChallenge)
    assert resp.status_code == 200, f'edit challenge failed:\n{resp.text}'

    if srcChallenge['type'] == 'DynamicAttachment':
        print('暂时不支持动态附件题目的复制！！！！！！！！！！！！！！！！！！！')
    else:
        # 复制flags
        if srcChallenge['flags']:
            endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}/flags'
            url = targetHost + endpoint
            flags = []
            for flag in srcChallenge['flags']:
                flags.append({
                    'flag': flag['flag'],
                })
            resp = targetSession.post(url, json = flags)
            assert resp.status_code == 200, f'copy flags failed:\n{resp.text}'
        
        # 复制附件
        srcAttachment = srcChallenge['attachment']
        if srcAttachment:
            if srcAttachment['type'] == 'Remote':
                endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}/attachment'
                url = targetHost + endpoint
                targetAttachment = {
                    'attachmentType': 'Remote',
                    'remoteUrl': srcAttachment['url']
                }
                resp = targetSession.post(url, json = targetAttachment)
                assert resp.status_code == 200, f'set attachment failed:\n{resp.text}'
            elif srcAttachment['type'] == 'Local':
                # 先下载附件
                srcUrl = srcAttachment['url']
                fileName = os.path.basename(srcUrl)
                resp = srcSession.get(srcHost + srcUrl)
                assert resp.status_code == 200, f'download attachment failed:\n{resp.text}'
                tmpPath = '/tmp/learnctf_attachment'
                with open(tmpPath, 'wb') as f:
                    f.write(resp.content)
                # 上传附件到/api/assets
                endpoint = '/api/assets'
                url = targetHost + endpoint
                with open(tmpPath, 'rb') as f:
                    resp = targetSession.post(url, files = {'files': (fileName, f)})
                    assert resp.status_code == 200, f'upload attachment failed:\n{resp.text}'
                # 设置附件
                hash = resp.json()[0]['hash']
                endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}/attachment'
                url = targetHost + endpoint
                targetAttachment = {
                    'attachmentType': 'Local',
                    'fileHash': hash,
                }
                resp = targetSession.post(url, json = targetAttachment)
                assert resp.status_code == 200, f'set attachment failed:\n{resp.text}'

    # 启用题目
    if srcChallenge['isEnabled']:
        endpoint = f'/api/edit/games/{gameId}/challenges/{challengeId}'
        url = targetHost + endpoint
        resp = targetSession.put(url, json = {'isEnabled': True})
        assert resp.status_code == 200, f'enable challenge failed:\n{resp.text}'

def copyGame(srcSession: requests.Session, srcHost: str, srcGame: dict,
             targetSession: requests.Session, targetHost: str, targetGame: dict):
    srcChallenges = getAllChallengesFromGame(srcSession, srcHost, srcGame)
    for srcChallenge in srcChallenges:
        print(f'复制题目{srcChallenge["title"]}...')
        srcChallenge = getChallengeFromGame(srcSession, srcHost, srcGame, srcChallenge['id'])
        copyChallengeForGame(srcSession, srcHost, srcChallenge,
                             targetSession, targetHost, targetGame)

# 打印所有比赛和序号，让用户选择需要复制的比赛，可以选择多个序号，用空格隔开
# 如果没有输入序号，复制所有比赛
def selectGame(games: list[dict]) -> dict:
    for i, game in enumerate(games):
        title = game['title']
        print(f'{i + 1}: {title}')
    while True:
        try:
            idxStr = input('请输入需要复制的比赛序号，多个序号用空格隔开，直接回车将复制所有比赛: ').strip()
            if not idxStr:
                return games
            idxStrs = idxStr.split()
            idxs = [int(idxStr) - 1 for idxStr in idxStrs]
            for idx in idxs:
                if idx <= 0 or idx > len(games):
                    raise ValueError
            return [games[idx] for idx in idxs]
        except ValueError:
            print('输入错误!请重新输入!')

def setupGroups() -> list[str]:
    print('请输入复制后所有比赛的分组，例如：23网安1 23网安2 其他，多个分组用空格隔开。')
    print('输入-1回车则不分组；直接回车则复制原比赛的分组。')
    groups = input('请输入：').strip().split()
    return groups

def main():
    print('请先登录源平台...')
    srcSession, srcHost = login()
    print('请再登录目标平台...')
    targetSession, targetHost = login()
    print('获取所有比赛...')
    games = getAllGames(srcSession, srcHost)
    # 按结束时间排序
    games.sort(key = lambda game: datetime.datetime.fromisoformat(game['end']).timestamp())
    print('请选择需要复制的比赛...')
    games = selectGame(games)
    print('配置比赛分组...')
    groups = setupGroups()

    for srcGame in games:
        title = srcGame['title']
        print(f'创建比赛: {title}...')
        targetGame = newGame(targetSession, targetHost, title)
        print(f'配置比赛: {title}...')
        setupGame(targetSession, targetHost, srcGame, targetGame, groups)
        print(f'复制比赛: {title}...')
        copyGame(srcSession, srcHost, srcGame,
                 targetSession, targetHost, targetGame)
    print('done!')

main()
