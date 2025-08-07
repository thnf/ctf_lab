#!/usr/bin/python3

import os
import subprocess

def getProjectIgnoreList():
    filename = '.problemignore'
    if not os.path.exists(filename):
        return []
    with open(filename) as f:
        return [line.strip() for line in f.readlines()]

def main():
    projectIngoreList = getProjectIgnoreList()
    for project in os.listdir('.'):
        if not os.path.isdir(project):
            continue
        if project in projectIngoreList:
            continue
        print(project)
        if os.path.exists(f'{project}/modules'):
            cmd = f'cd {project} && python3 modules/init.py && docker build -t {project} --build-context modules=modules . && cd ..'
        else:
            cmd = f'cd {project} && docker build -t {project} . && cd ..'
        subprocess.check_call(cmd, shell = True)

main()
