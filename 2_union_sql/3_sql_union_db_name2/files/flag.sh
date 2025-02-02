#!/bin/sh

randomStr="TODO"
genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
}

# SQL查询时添加随机数量的字段（1-4个）
randomColumns=""
genRandomColumns() {
    n=$(($RANDOM % 4 + 1))
    for i in $(seq 1 $n); do
        randomColumns="$randomColumns ,1"
    done
}
genRandomColumns


# 随机数据库名
genRandomStr
databaseName="flag_${randomStr}_txt"

mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE users ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id));  INSERT INTO users (username, passwd) VALUES ('Dumb', '123456'), ('Angelina', '123456'), ('Dummy', '888888'), ('secure', '123456'), ('stupid', '888888'), ('superman', '123456'), ('batman', '888888'), ('admin', 'sdklfjsld&^#(&FFKKD73ff');" -uroot -proot
mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE users2 ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO users (username, passwd) VALUES ('Dumb2', '123456'), ('Angelina2', '123456'), ('Dummy2', '888888'), ('secure2', '123456'), ('stupid2', '888888'), ('superman2', '123456'), ('batman2', '888888'), ('admin2', 'sdklfjsld&^#(&FFKKD73ff');" -uroot -proot

sed -i "/TODO_DB_NAME/ a \$db_name = \"$databaseName\";" /var/www/html/index.php
sed -i "/TODO_RANDOM_COLUMNS/ a \$random_columns = \"$randomColumns\";" /var/www/html/index.php
echo $GZCTF_FLAG > /var/www/html/$databaseName

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
