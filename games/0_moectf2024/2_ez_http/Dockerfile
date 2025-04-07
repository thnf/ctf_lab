FROM base_nginx_php_74

COPY app /tmp/app
RUN mv /tmp/app/html/* /var/www/html && \
    chown -R www-data:www-data /var/www/html && \
    mv /tmp/app/flag.sh /flag.sh