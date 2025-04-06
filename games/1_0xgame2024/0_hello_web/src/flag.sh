#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-9)
}

genRandomStr 
FILE_NAME="f$randomStr"
# FLAG_PART1是$GZCTF_FLAG的前10个字符
FLAG_PART1=$(echo $GZCTF_FLAG | cut -c 1-10)
# FLAG_PART2是$GZCTF_FLAG的后半部分
# 从第11个字符开始，到字符串的末尾
FLAG_PART2=$(echo $GZCTF_FLAG | cut -c 11-)
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag

sed -i "s/FILE_NAME/$FILE_NAME/" /var/www/html/index.html
mv /var/www/html/flag.php /var/www/html/$FILE_NAME.php
sed -i "s/FLAG_PART1/$FLAG_PART1/" /var/www/html/index.html
sed -i "s/FLAG_PART2/$FLAG_PART2/" /var/www/html/$FILE_NAME.php