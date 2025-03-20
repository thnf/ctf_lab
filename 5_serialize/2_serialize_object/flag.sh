#!/bin/sh
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh

randomInt=0
genRandomInt() {
    min=$1
    max=$2
    range=$((max - min + 1))
    randomInt=$((RANDOM % range + min))
}

genRandomInt 18 50
sed -i "s/18/$randomInt/" /var/www/html/index.php
