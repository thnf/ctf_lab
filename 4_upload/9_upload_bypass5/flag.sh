#!/bin/sh
randomStr="TODO"
function genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
}
genRandomStr

echo $GZCTF_FLAG > /flag_${randomStr}.txt
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
