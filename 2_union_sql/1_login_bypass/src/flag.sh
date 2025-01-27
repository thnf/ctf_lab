#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | awk '{print $1}')
}

# 随机用户名
genRandomStr
username="username_${randomStr}"
# 随机密码
genRandomStr
passwd="passwd_${randomStr}"

mysql -e "CREATE DATABASE IF NOT EXISTS hzuctf; USE hzuctf;CREATE TABLE users ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(50) NOT NULL, passwd varchar(200) NOT NULL, PRIMARY KEY (id)); INSERT INTO users (username, passwd) VALUES ('$username', '$passwd')" -uroot -proot

sed -i "3 a \$FLAG=\"$GZCTF_FLAG\";" /var/www/html/login.php

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag

