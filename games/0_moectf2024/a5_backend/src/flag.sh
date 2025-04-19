#!/bin/sh
randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | awk '{print $1}')
}

genRandomStr
password=randomStr
sed -i "s/PASSWORD_TODO/$password/g" /var/www/html/db.sql

sed -i "s/moectf{testflag}/$GZCTF_FLAG/" /var/www/html/admin/login.php
GZCTF_FLAG=not_flag
export GZCTF_FLAG=not_flag