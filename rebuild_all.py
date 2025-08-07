#!/usr/bin/python3

import os
import subprocess

def getProjectIgnoreList(dirname):
    filename = os.path.join(dirname, '.problemignore')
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

def main():
    buildBase()

main()
