FROM base_nginx_php_74_mysql

COPY ./files /tmp/
RUN cp -rf /tmp/html/ /var/www/ \
    && rm -f /var/www/html/index.php \
    && cp -f /tmp/flag.sh /flag.sh \
    && cp -f /tmp/init.sh /init.sh \
    && chown -R www-data:www-data /var/www/html \
    && sed -i 's/skip-networking/#skip-networking/' /etc/my.cnf.d/mariadb-server.cnf
