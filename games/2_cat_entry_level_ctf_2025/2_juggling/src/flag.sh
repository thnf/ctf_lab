#!/bin/sh

# 生成randomNum,包含30位1-9的数字
randomNum=$(cat /dev/urandom | tr -dc '1-9' | fold -w 30 | head -n 1)
password="0e$randomNum"
sed -i "s/PASSWORD_TODO/$password/" /var/www/html/index.php
sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /var/www/html/index.php

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag