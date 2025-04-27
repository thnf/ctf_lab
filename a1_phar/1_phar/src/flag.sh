#!/bin/sh
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | awk '{print $1}' | cut -c 1-6)
}

genRandomStr
filename="f${randomStr}.phar"
sed -i "s/filename/$filename/" /var/www/html/index.php
