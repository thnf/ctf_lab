#!/usr/bin/python3

import os
import subprocess
import utils as UTILS

def buildBase():
    ret = []
    projectIngoreList = UTILS.getProjectIgnoreList('base')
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

def buildNormalProblems(homeDir: str):
    ret = []
    for dirname in os.listdir(homeDir):
        if not UTILS.isProblemStart(dirname):
            continue
        gamePath = os.path.join(homeDir, dirname)
        if not os.path.isdir(gamePath):
            continue
        projectIngoreList = UTILS.getProjectIgnoreList(gamePath)
        for subdirname in os.listdir(gamePath):
            path = os.path.join(gamePath, subdirname)
            if subdirname in projectIngoreList:
                continue
            if not os.path.isdir(path):
                continue
            if not UTILS.isProblemStart(subdirname):
                continue
            if os.path.exists(os.path.join(path, 'build.sh')) and subdirname.endswith('_sysbox_runc'):
                cmd = f'cd {path} && bash ./build.sh && cd -'
                print('build...')
            else:
                tag = f'{dirname}_{subdirname}'
                cmd = f'cd {path} && docker build -t {tag} . && cd -'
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
    cmd = f'cd z9_learn/xssplatform/src && docker build -t {tag} . && cd -'
    print(tag)
    subprocess.check_call(cmd, shell = True)
    ret.append(tag)
    return ret

def main():
    images = []
    images.extend(buildBase())
    images.extend(buildNormalProblems('.'))
    images.extend(buildLearnXssplatform())
    images.extend(buildNormalProblems('games'))
    allImages = ' '.join(images)
    print(allImages)

    print('save images to images.tar ...')
    cmd = f'docker save -o images.tar {allImages}'
    subprocess.check_call(cmd, shell = True)
    print('done')

main()
