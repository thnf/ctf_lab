#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid | md5sum | cut -c 1-4)
}

# 随机数据库名
genRandomStr
databaseName="d${randomStr}"
# 随机表名
genRandomStr
tableName="t${randomStr}"
# 随机列名
genRandomStr
columnName="c${randomStr}"

mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE users ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO users (username, passwd) VALUES ('Dumb', '54521'), ('Angelina', '122345'), ('Dummy', '1245'), ('secure', '12345'), ('stupid', 'ksdjfkl'), ('superman', 'sdkfljkds'), ('batman', 'skldjfs'), ('admin', 'sdklfjsld'); " -uroot -proot
mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE $tableName ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, $columnName varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO $tableName (username, $columnName) VALUES ('aa', '$GZCTF_FLAG')" -uroot -proot

sed -i "s/DATABASE_NAME/$databaseName/" /var/www/html/.hint.txt
sed -i "s/TABLE_NAME/$tableName/" /var/www/html/.hint.txt
sed -i "s/COLUMN_NAME/$columnName/" /var/www/html/.hint.txt

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
