apk add --update --no-cache mysql mysql-client && \
mariadb-install-db --user=mysql --datadir=/var/lib/mysql && \
sh -c 'mariadbd-safe &' && \
sleep 15s && \
mariadb-admin -uroot password 'root'
