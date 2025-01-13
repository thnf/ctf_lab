#!/bin/sh
sed -i "800 a <!-- $GZCTF_FLAG -->" /var/www/html/index.html
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
