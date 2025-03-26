#!/bin/sh
function rand(){
 min=$1
 max=$(($2-$min+1))
 num=$(($RANDOM+1000000000)) #增加一个10位的数再求余
 echo $(($num%$max+$min))
}
rnd=$(rand 1000 9999)
sed -i "2 a \$password = '$rnd';" /var/www/html/login.php
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
