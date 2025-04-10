FROM base_nginx_php_74
COPY src /tmp/src
RUN mv /tmp/src/html/* /var/www/html && \
    chown -R www-data:www-data /var/www/html && \
    mv /tmp/src/flag.sh /flag.sh
