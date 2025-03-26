#!/bin/sh
rnd=$(shuf -n 1 /sedb.txt|tr -d '\n\r')
rm /sedb.txt
sed -i "2 a \$password = '$rnd';" /var/www/html/login.php
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
