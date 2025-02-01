#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
}

# 随机数据库名
genRandomStr
databaseName="flag_${randomStr}_txt"

mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE users ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO users (username, passwd) VALUES ('Dumb', '54521'), ('Angelina', '122345'), ('Dummy', '1245'), ('secure', '12345'), ('stupid', 'ksdjfkl'), ('superman', 'sdkfljkds'), ('batman', 'skldjfs'), ('admin', 'sdklfjsld'); " -uroot -proot
mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE users2 ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO users2 (username, passwd) VALUES ('Dumb2', '54521'), ('Angelina2', '122345'), ('Dummy2', '1245'), ('secure2', '12345'), ('stupid2', 'ksdjfkl'), ('superman2', 'sdkfljkds'), ('batman2', 'skldjfs'), ('admin2', 'sdklfjsld'); " -uroot -proot

sed -i "/TODO_DB_NAME/ a \$db_name = \"$databaseName\";" /var/www/html/index.php
echo $GZCTF_FLAG > /var/www/html/$databaseName

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
