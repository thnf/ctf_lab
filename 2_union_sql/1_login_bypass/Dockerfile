FROM base_nginx_php_74_mysql

COPY files /tmp/files

RUN mv /tmp/files/html/* /var/www/html && \ 
    mv /tmp/files/flag.sh /flag.sh


