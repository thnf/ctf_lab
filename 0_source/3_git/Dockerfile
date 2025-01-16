FROM base_web_nginx_php_74
COPY flag.sh /flag.sh
COPY src/html /var/www/html
RUN apk add git
RUN chown -R www-data:www-data /var/www/html
