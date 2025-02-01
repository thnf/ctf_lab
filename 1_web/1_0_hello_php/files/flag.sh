#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | awk '{print $1}')
}

genRandomStr
export RANDOM_OUTPUT=$randomStr
sed -i "s/RANDOM_OUTPUT/$RANDOM_OUTPUT/" /var/www/html/.hint.txt
