FROM base_nginx_php_74
COPY src/html /var/www/html
COPY flag.sh /flag.sh
COPY birthday.txt /birthday.txt
RUN chown -R www-data:www-data /var/www/html
