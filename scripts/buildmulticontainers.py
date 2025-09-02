#!/usr/bin/python3
import subprocess

def readMultiContainers():
    with open('scripts/files/multi_containers.txt', 'r') as f:
        lines = f.readlines()
    return [line.strip() for line in lines]

def main():
    items = readMultiContainers()
    for item in items:
        cmd = f'cd {item} && bash ./build.sh'
        print(f'run: {cmd}')
        subprocess.check_call(cmd, shell = True)

if __name__ == '__main__':
    main()