#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-4)
}

genRandomStr
export RANDOM_ARG_NAME=a$randomStr
sed -i "s/RANDOM_ARG_NAME/$RANDOM_ARG_NAME/" /var/www/html/.hint.txt
