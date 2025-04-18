FROM base_nginx_php_74

COPY src /tmp

RUN mv /tmp/html/* /var/www/html \
    && chown -R www-data:www-data /var/www/html \
    && mv -f /tmp/flag.sh /flag.sh \
    && mv -f /tmp/flag /flag
    