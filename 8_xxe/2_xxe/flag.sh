#!/bin/sh
sed -i "2 a \$flag=\"$GZCTF_FLAG\";" /var/www/html/login.php
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
