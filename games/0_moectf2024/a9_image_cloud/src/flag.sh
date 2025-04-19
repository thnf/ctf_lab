#!/bin/sh
sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /home/python/app/init.py
GZCTF_FLAG=not_flag
export GZCTF_FLAG=not_flag

python3 /home/python/app/init.py 2>&1 >>/var/log/flag.log &
python3 /home/python/app/main2.py 2>&1 >>/var/log/flag.log &