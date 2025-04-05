#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-9)
}

genRandomStr 
tableName="t$randomStr"
genRandomStr 
columnName="c$randomStr"
sed -i "s/TABLE_NAME_TODO/$tableName/" /home/python/app/init.sql
sed -i "s/COLUMN_NAME_TODO/$columnName/" /home/python/app/init.sql
sed -i "s/TABLE_NAME_TODO/$tableName/" /home/python/app/main.py
sed -i "s/COLUMN_NAME_TODO/$columnName/" /home/python/app/main.py
sed -i "s/FLAG_TODO/$GZCTF_FLAG/" /home/python/app/main.py
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag