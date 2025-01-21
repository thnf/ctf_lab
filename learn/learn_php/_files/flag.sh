#!/bin/sh

su node -c "cd && cd code-server && npx code-server --auth=none --locale=zh-cn --disable-update-check --disable-telemetry --disable-workspace-trust --disable-getting-started-override /var/www/html &"

databaseName="test"
tableName="users"
mysql -e "CREATE DATABASE IF NOT EXISTS $databaseName; USE $databaseName;CREATE TABLE $tableName ( id int(3) NOT NULL AUTO_INCREMENT, username varchar(255) NOT NULL, passwd varchar(255) NOT NULL, PRIMARY KEY (id)); INSERT INTO $tableName (username, passwd) VALUES ('Dumb', '54521'), ('Angelina', '122345'), ('Dummy', '1245'), ('secure', '12345'), ('stupid', 'ksdjfkl'), ('superman', 'sdkfljkds'), ('batman', 'skldjfs'), ('admin', 'sdklfjsld'); " -uroot -proot

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag

rm -f /flag.sh
