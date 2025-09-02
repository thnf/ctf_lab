#!/usr/bin/python3

import os
import subprocess
import argparse
import datetime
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
            # 多容器项目，需要在部署时执行build.sh脚本来生成镜像
            if os.path.exists(os.path.join(path, 'build.sh')) and subdirname.endswith('_sysbox_runc'):
                depPath = os.path.join(path, 'dep_images.txt')
                if os.path.exists(depPath): # 依赖的容器镜像
                    with open(depPath) as f:
                        lines = f.readlines()
                    for line in lines:
                        name = line.strip()
                        imagePath = os.path.join(path, 'app', name)
                        cmd = f'cd {imagePath} && docker build -t {name} . && cd -'
                        print(f'build {name} ...')
                        subprocess.check_call(cmd, shell = True)
                        ret.append(name) # 将依赖的容器镜像打包
            # 单容器项目
            else:
                tag = f'{dirname}_{subdirname}'
                cmd = f'cd {path} && docker build -t {tag} . && cd -'
                print(f'build {tag} ...')
                subprocess.check_call(cmd, shell = True)
                ret.append(tag)
    return ret

def buildLearnXssplatform():
    ret = []

    for tag in ['nginx:1.27', 'mariadb:10.11']:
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

def buildMyGZCTF():
    ret = []

    for tag in ['postgres:17.2-alpine', 'redis:8.0-M02-alpine']:
        print(f'pull {tag} ...')
        cmd = f'docker pull {tag}'
        subprocess.check_call(cmd, shell = True)
        ret.append(tag)

    tag = 'xiangxw/mygzctf-v0.24.0-patch.1'
    cmd = f'cd ../mygzctf/src && docker build -t {tag} . && cd -'
    print(tag)
    subprocess.check_call(cmd, shell = True)
    ret.append(tag)
    return ret

def main():
    parser = argparse.ArgumentParser(description = '容器镜像构建工具')
    parser.add_argument('--no_export', action = 'store_true',
                        default = False, help = '不导出容器镜像(默认会导出所有容器镜像到images.tar)')
    args = parser.parse_args()

    images = []
    images.extend(buildBase())
    images.extend(buildNormalProblems('.'))
    images.extend(buildNormalProblems('games'))
    images.extend(buildLearnXssplatform())
    images.extend(buildMyGZCTF())
    images.sort()
    allImages = ' '.join(images)

    # 将allImages写入文件，每个名称一行
    with open('all_images.txt', 'w') as f:
        f.write('\n'.join(images))
    print(allImages)

    if not args.no_export:
        print('save images to images.tar ...')
        now = datetime.datetime.now()
        timeStr = now.strftime("%Y%m%d_%H%M%S")
        cmd = f'docker save {allImages} | xz -T 0 -z > images_{timeStr}.tar.xz'
        subprocess.check_call(cmd, shell = True)
        print('done')

main()
