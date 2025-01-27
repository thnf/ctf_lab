#!/bin/sh
sed -i "1 a header(\"MY_FLAG: $GZCTF_FLAG\");" /var/www/html/index.php
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
