#!/bin/sh
rnd=$(shuf -n 1 /birthday.txt|tr -d '\n\r')
rm /birthday.txt
sed -i "2 a \$password = '$rnd';" /var/www/html/login.php
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
