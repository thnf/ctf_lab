#!/bin/sh

FLAG=$(echo $GZCTF_FLAG|base64)
FLAG1=$(echo $FLAG|cut -c 1-5)
FLAG2=$(echo $FLAG|cut -c 6-10)
FLAG3=$(echo $FLAG|cut -c 11-15)
FLAG4=$(echo $FLAG|cut -c 16-20)
FLAG5=$(echo $FLAG|cut -c 21-25)
FLAG6=$(echo $FLAG|cut -c 26-30)
FLAG7=$(echo $FLAG|cut -c 31-)
sed -i "s/FLAG_TODO/$FLAG1/" /var/www/html/flag1ab.html
sed -i "s/FLAG_TODO/$FLAG2/" /var/www/html/flag2hh.php
sed -i "s/FLAG_TODO/$FLAG3/" /var/www/html/flag3cad.php
sed -i "s/FLAG_TODO/$FLAG4/" /var/www/html/flag4bbc.php
sed -i "s/FLAG_TODO/$FLAG5/" /var/www/html/flag5sxr.php
sed -i "s/FLAG_TODO/$FLAG6/" /var/www/html/flag6diw.php
echo $FLAG7 > /flag7
GZCTF_FLAG=not_flag
export GZCTF_FLAG=not_flag
