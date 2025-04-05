FROM base_nginx_php_74

COPY ./src /var/www/html/

RUN chown -R www-data:www-data /var/www/html/ && \
    mv /var/www/html/flag.sh /flag.sh