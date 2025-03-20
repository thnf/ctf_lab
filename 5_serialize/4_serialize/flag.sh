#!/bin/sh

randomInt=0
genRandomInt() {
    min=$1
    max=$2
    range=$((max - min + 1))
    randomInt=$((RANDOM % range + min))
}

genRandomInt 1 10000

echo $GZCTF_FLAG > /flag_${randomInt}.txt
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
