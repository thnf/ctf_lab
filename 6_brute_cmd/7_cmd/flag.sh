#!/bin/sh
randomStr="TODO"
function genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
}
genRandomStr
sed -i "1 a \$flag='$GZCTF_FLAG';" /var/www/html/flag.php
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
