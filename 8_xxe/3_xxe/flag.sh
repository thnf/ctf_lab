#!/bin/sh
function rand(){
 min=$1
 max=$(($2-$min+1))
 num=$(($RANDOM+1000000000)) #增加一个10位的数再求余
 echo $(($num%$max+$min))
}
rnd=$(rand 7000 7999)
rnd2=$(rand 680 789987)
mv /web /web$rnd2
nohup python3 -m http.server -d /web$rnd2 $rnd &
sed -i "/flag_here/ a $GZCTF_FLAG" /web$rnd2/index.html
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
