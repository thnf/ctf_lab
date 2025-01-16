#!/bin/sh
git config --global --add safe.directory /var/www/html
git config --global user.email "ctf@ctf.com"
git config --global user.name "ctfer"
sed -i "9 a <!-- $GZCTF_FLAG -->" /var/www/html/index.html
cd /var/www/html && git init && git add index.html && git commit -m "init"
sed -i '10 d' /var/www/html/index.html
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
