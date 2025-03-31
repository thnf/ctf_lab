#!/bin/sh
function rand(){
 min=$1
 max=$(($2-$min+1))
 num=$(($RANDOM+1000000000)) #增加一个10位的数再求余
 echo $(($num%$max+$min))
}
#rnd=$(rand 7000 700099)
sed -i "/flag_here/ a \$flag=\"$GZCTF_FLAG\";" /var/www/html/index.php
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
