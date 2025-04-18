#!/bin/sh
randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | awk '{print $1}')
}
# 随机用户名
genRandomStr
username="user_${randomStr}"
sed -i "s/USERNAME_TODO/$username/g" /var/www/html/db.sql
# 随机密码
genRandomStr
passwd="passwd_${randomStr}"
sed -i "s/PASSWORD_TODO/$passwd/g" /var/www/html/db.sql

sed -i "s/moectf{test}/$GZCTF_FLAG/g" /var/www/html/login.php

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag