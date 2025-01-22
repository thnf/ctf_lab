#!/bin/sh

randomStr='TODO'
genRandomStr() {
    randomStr=$(md5sum /proc/sys/kernel/random/uuid|cut -c 1-$1)
}

genRandomStr 4
randomArg=$randomStr
sed -i "s/TODO/$randomArg/" /var/www/html/index.php

echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
