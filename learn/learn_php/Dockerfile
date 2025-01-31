FROM base_nginx_php_74_mysql_atheos_phpmyadmin

COPY files /tmp/files

RUN mv /tmp/files/html/*.php /var/www/html && \
    chown -R www-data:www-data /var/www/html
