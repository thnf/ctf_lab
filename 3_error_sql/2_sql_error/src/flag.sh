#!/bin/bash

randomStr="TODO"
function genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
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

#mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName; CREATE TABLE IF NOT EXISTS \`${tableName}\` (\`${columnName}\` varchar(255) NOT NULL) ENGINE=MyISAM  DEFAULT CHARSET=utf8; INSERT INTO \`${tableName}\` VALUES ('$GZCTF_FLAG');" -uroot -proot

mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE users ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO users (username, passwd) VALUES ('Dumb', '54521'), ('Angelina', '122345'), ('Dummy', '1245'), ('secure', '12345'), ('stupid', 'ksdjfkl'), ('superman', 'sdkfljkds'), ('batman', 'skldjfs'), ('admin', 'sdklfjsld'); " -uroot -proot

# 随机文件名
genRandomStr
FLAG_FILE="flag_${randomStr}_txt"
mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE $tableName ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, $columnName varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO $tableName (username, $columnName) VALUES ('aa', '$FLAG_FILE')" -uroot -proot

sed -i "/TODO_DB_NAME/ a \$db_name = \"$databaseName\";" /var/www/html/index.php

echo $GZCTF_FLAG > /var/www/html/$FLAG_FILE
export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
