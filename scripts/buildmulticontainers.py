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
        while True:
            print(f'run: {cmd}')
            try:
                subprocess.check_call(cmd, shell = True)
                break
            except subprocess.CalledProcessError as e:
                print('命令执行失败，将会重新执行')

if __name__ == '__main__':
    main()
