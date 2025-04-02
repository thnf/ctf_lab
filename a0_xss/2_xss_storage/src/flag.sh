#!/bin/bash

randomStr="TODO"
function genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
}

mysql -e "CREATE DATABASE IF NOT EXISTS hzuctf; USE hzuctf;CREATE TABLE posts ( id int(3) NOT NULL AUTO_INCREMENT, comment varchar(2550) NOT NULL, PRIMARY KEY (id));" -uroot -proot

sed -i "s/flag_TODO/$GZCTF_FLAG/" /var/www/html/index.php

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
