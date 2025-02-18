#!/bin/sh
git config --global --add safe.directory /var/www/html
git config --global user.email "ctf@ctf.com"
git config --global user.name "ctfer"

# init
cd /var/www/html
git init
git add index.html
git commit -m "init"

# add flag
sed -i "9 a <!-- $GZCTF_FLAG -->" index.html
git add index.html
git commit -m "add flag"

# remove flag
sed -i '10 d' index.html
sed -i '9 a <h1>小小黑客，还想看我flag，聪明的我已经把它删掉了！哈哈。。。除非你有工具可以把.git目录全下载下来！</h1>' /var/www/html/index.html
git add index.html
git commit -m "remove flag"

export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
