FROM base_nginx_php_74

COPY src /tmp

RUN mv /tmp/html/* /var/www/html/ \
    && chown -R www-data:www-data /var/www/html \
    && cp -f /tmp/hint.txt /hint.txt \
    && mv /tmp/flag.sh /flag.sh
