function rand(){
 min=$1
 max=$(($2-$min+1))
 num=$(($RANDOM+1000000000)) #增加一个10位的数再求余
 echo $(($num%$max+$min))
}
rnd1=$(rand 3 254)
rnd2=$(rand 3 254)
echo "IP1=$rnd1" >> /app/.env
echo "IP2=$rnd2" >> /app/.env
echo "GZCTF_FLAG=`cat /flag`" >> /app/.env
rm /flag

docker compose up -d
