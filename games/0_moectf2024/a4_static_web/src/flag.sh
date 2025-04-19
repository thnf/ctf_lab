#!/bin/sh
sed -i "s/moectf{test}/$GZCTF_FLAG/g" /var/www/html/flag.php

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | awk '{print $1}')
}

# 随机文件名
genRandomStr
filename="f${randomStr}"
mv /var/www/html/final1l1l_challenge.php /var/www/html/${filename}.php
sed -i "s/final1l1l_challenge/${filename}/g" /var/www/html/api/get/index.php