#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-9)
}

genRandomStr 
FILE1="a$randomStr"
genRandomStr 
FILE2="b$randomStr"
sed -i "s/FILE1/$FILE1/" /var/www/html/index.php
mv /var/www/html/FILE1.php /var/www/html/$FILE1.php
sed -i "1 a header(\"MY_FLAG: $GZCTF_FLAG\");" /var/www/html/$FILE1.php
sed -i "s/FILE2/$FILE2/" /var/www/html/$FILE1.php
mv /var/www/html/FILE2.php /var/www/html/$FILE2.php
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
