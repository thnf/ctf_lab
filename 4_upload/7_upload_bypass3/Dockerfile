FROM base_nginx_php_74
ENV NGINX_PHP_EXTENSIONS=php|phtml|pht
ENV PHP_LIMIT_EXTENSIONS=".php .phtml .pht"
COPY src/html /var/www/html
COPY flag.sh /flag.sh
RUN chown -R www-data:www-data /var/www/html
