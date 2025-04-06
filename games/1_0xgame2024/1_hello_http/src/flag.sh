#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-9)
}

sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /var/www/html/index.php
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag