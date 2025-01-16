#!/bin/sh
sed -i "2 a echo '${GZCTF_FLAG:0:10}';" /var/www/html/.index.php.swp
echo ${GZCTF_FLAG:10} > /var/www/html/robots.txt
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
