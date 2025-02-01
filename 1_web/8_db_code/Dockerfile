FROM base_nginx_php_74_mysql_atheos

COPY files /tmp/files

RUN mv /tmp/files/flag.sh /flag.sh && \
    mv /tmp/files/html/* /var/www/html && \
    mv /tmp/files/html/.hint.txt /var/www/html
