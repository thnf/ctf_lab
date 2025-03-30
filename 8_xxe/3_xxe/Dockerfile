FROM base_nginx_php_74
COPY src/html /var/www/html
COPY web /web
COPY flag.sh /flag.sh
RUN chown -R www-data:www-data /var/www/html && \
    apk add python3
