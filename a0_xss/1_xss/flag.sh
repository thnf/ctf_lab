#!/bin/sh
sed -i "s/flag_TODO/$GZCTF_FLAG/" /var/www/html/index.php
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
