#!/bin/sh
echo $GZCTF_FLAG > /var/www/html/flag.txt
export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag