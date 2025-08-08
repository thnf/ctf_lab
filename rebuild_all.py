#!/usr/bin/python3

import os
import re
import subprocess

def getProjectIgnoreList(dirpath):
    filename = os.path.join(dirpath, '.problemignore')
    if not os.path.exists(filename):
        return []
    with open(filename) as f:
        return [line.strip() for line in f.readlines()]

def buildBase():
    ret = []
    projectIngoreList = getProjectIgnoreList('base')
    for project in os.listdir('base'):
        if not os.path.isdir(f'base/{project}'):
            continue
        if project in projectIngoreList:
            continue
        print(project)
        if os.path.exists(f'base/{project}/modules'):
            cmd = f'cd base/{project} && python3 modules/init.py && docker build -t {project} --build-context modules=modules . && cd ../..'
        else:
            cmd = f'cd base/{project} && docker build -t {project} . && cd ../..'
        subprocess.check_call(cmd, shell = True)
        ret.append(project)
    return ret

pattern = re.compile(r'(\d|[a-z]\d)_')
# 判断name是否是以"数字_"开头或"字母_"开头
def isProblemStart(name: str):
    return pattern.match(name)

# docker build的tag
def getDockerBuildTag():
    cwd = os.getcwd()
    head, part2 = os.path.split(cwd)
    if not isProblemStart(part2): return part2
    head, part1 = os.path.split(head)
    if not isProblemStart(part1): return part2
    return f'{part1}_{part2}'

def buildNormalProblems():
    ret = []
    for dirname in os.listdir('.'):
        if not os.path.isdir(dirname):
            continue
        if not isProblemStart(dirname):
            continue
        for subdirname in os.listdir(dirname):
            path = f'{dirname}/{subdirname}'
            if not os.path.isdir(path):
                continue
            if not isProblemStart(dirname):
                continue
            tag = f'{dirname}_{subdirname}'
            cmd = f'cd {path} && docker build -t {tag} . && cd -'
            print(tag)
            subprocess.check_call(cmd, shell = True)
            ret.append(tag)
    return ret

def buildLearnProblems():
    ret = []
    projectIngoreList = getProjectIgnoreList('learn')
    for subdirname in os.listdir('learn'):
        if subdirname in projectIngoreList:
            continue
        if not isProblemStart(subdirname):
            continue
        path = f'learn/{subdirname}'
        if not os.path.isdir(path):
            continue
        tag = subdirname
        cmd = f'cd {path} && docker build -t {tag} . && cd -'
        print(tag)
        subprocess.check_call(cmd, shell = True)
        ret.append(tag)
    return ret

def buildGameProblems():
    ret = []
    for game in os.listdir('games'):
        if not isProblemStart(game):
            continue
        gamePath = f'games/{game}'
        if not os.path.isdir(gamePath):
            continue
        for problem in os.listdir(gamePath):
            if not isProblemStart(problem):
                continue
            problemPath = f'{gamePath}/{problem}'
            if not os.path.isdir(problemPath):
                continue
            tag = f'{game}_{problem}'
            cmd = f'cd {problemPath} && docker build -t {tag} . && cd -'
            print(tag)
            subprocess.check_call(cmd, shell = True)
            ret.append(tag)
    return ret

def buildLearnXssplatform():
    ret = []

    for tag in ['nginx:1.27', 'mariadb:10']:
        print(f'pull {tag} ...')
        cmd = f'docker pull {tag}'
        subprocess.check_call(cmd, shell = True)
        ret.append(tag)

    tag = 'php_for_learn_xssplatform'
    cmd = f'cd learn/learn_xssplatform/src && docker build -t {tag} . && cd -'
    print(tag)
    subprocess.check_call(cmd, shell = True)
    ret.append(tag)
    return ret

def main():
    images = []
    images.extend(buildBase())
    images.extend(buildNormalProblems())
    images.extend(buildLearnProblems())
    images.extend(buildLearnXssplatform())
    images.extend(buildGameProblems())
    allImages = ' '.join(images)
    print(allImages)

    print('save images to images.tar ...')
    cmd = f'docker save -o images.tar {allImages}'
    subprocess.check_call(cmd, shell = True)
    print('done')

main()
