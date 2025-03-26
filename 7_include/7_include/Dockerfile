FROM base_nginx_php_74
COPY src/html /var/www/html
COPY flag.sh /flag.sh
RUN chown -R www-data:www-data /var/www/html \
    && mv /usr/local/etc/php/php.ini-production /usr/local/etc/php/php.ini \
    && sed -i 's/allow_url_include = Off/allow_url_include = On/' /usr/local/etc/php/php.ini
