#!/usr/bin/python3

import os
import re
import subprocess

projects = [
    'base_nginx',
    'base_nginx_flask',
    'base_flask',
    'base_flask_gmpy2',
    'base_nginx_php_74_gd_mysql',
    'base_docker_compose_app',
    'base_xssbot',
    # 以上是依赖第三方镜像的
    'base_nginx_php_74',
    'base_nginx_php_74_atheos',
    'base_nginx_php_74_atheos_judge',
    'base_nginx_php_74_mysql',
    'base_nginx_php_74_mysql_atheos',
    'base_nginx_php_74_mysql_atheos_phpmyadmin',
    'base_nginx_php_74_mysql_atheos_judge',
]

def main():
    for project in projects:
        print(project)
        if os.path.exists(f'{project}/modules'):
            cmd = f'cd {project} && python3 modules/init.py && docker build -t {project} --build-context modules=modules . && cd ..'
        else:
            cmd = f'cd {project} && docker build -t {project} . && cd ..'
        subprocess.check_call(cmd, shell = True)

main()
