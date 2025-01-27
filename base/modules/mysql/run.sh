#!/bin/sh

mysql_ready() {
	mysqladmin ping --socket=/run/mysqld/mysqld.sock --user=root --password=root > /dev/null 2>&1
}

mysqld_safe &

while !(mysql_ready)
do
    echo "waiting for mysql ..."
    sleep 1
done

if [ -f /var/www/html/db.sql ]; then
    mysql -e "source /var/www/html/db.sql" -uroot -proot
    rm -f /var/www/html/db.sql
fi
