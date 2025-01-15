#!/bin/sh

sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /app/html/index.html
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
