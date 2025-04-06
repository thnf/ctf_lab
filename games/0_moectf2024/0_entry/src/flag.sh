#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-9)
}

genRandomStr 
FILE_NAME="f$randomStr"

sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /var/www/html/flag.php
mv /var/www/html/flag.php /var/www/html/$FILE_NAME.php
sed -i "s/FILE_NAME_TODO/$FILE_NAME/" /var/www/html/robots.txt

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
