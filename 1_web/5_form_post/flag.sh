#!/bin/sh

randomStr='TODO'
genRandomStr() {
    randomStr=$(md5sum /proc/sys/kernel/random/uuid|cut -c 1-$1)
}

# 用户名
genRandomStr 4
USERNAME="username_$randomStr"
sed -i "s/USERNAME/$USERNAME/" /var/www/html/index.html
sed -i "s/USERNAME/$USERNAME/" /var/www/html/login.php

# 密码
genRandomStr 4
PASSWD="passwd_$randomStr"
sed -i "s/PASSWD/$PASSWD/" /var/www/html/index.html
sed -i "s/PASSWD/$PASSWD/" /var/www/html/login.php

# login.php文件名
genRandomStr 4
LOGIN_FILENAME="login_$randomStr"
sed -i "s/LOGIN_FILENAME/$LOGIN_FILENAME/" /var/www/html/index.html
mv /var/www/html/login.php /var/www/html/$LOGIN_FILENAME.php

echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
