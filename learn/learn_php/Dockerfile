FROM base_nginx_php_74_mysql_atheos_phpmyadmin

ENV RECORD_NGINX_LOG=0

COPY files /tmp/files

RUN mv /tmp/files/html/* /var/www/html && \
    chown -R www-data:www-data /var/www/html && \
    echo "allow_url_include = On" >> /usr/local/etc/php/php.ini && \
    echo "phar.readonly = Off" >> /usr/local/etc/php/php.ini
