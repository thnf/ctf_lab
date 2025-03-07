FROM base_nginx_php_74
COPY src/html /var/www/html
COPY flag.sh /flag.sh
RUN chown -R www-data:www-data /var/www/html \
    && echo "user_ini.cache_ttl = 5" >> $PHP_INI_DIR/php.ini
