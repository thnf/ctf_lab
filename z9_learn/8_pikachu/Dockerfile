FROM base_nginx_php_74_expect_mysql

ENV RECORD_NGINX_LOG=0

ARG PHPMYADMIN_FILENAME=phpMyAdmin-5.2.3-all-languages

COPY ./pikachu /tmp/pikachu
COPY --from=download web/$PHPMYADMIN_FILENAME.zip /tmp/pikachu
RUN rm -rf /var/www/html \
    && unzip /tmp/pikachu/$PHPMYADMIN_FILENAME.zip -d /tmp/pikachu \
    && mv /tmp/pikachu/$PHPMYADMIN_FILENAME /tmp/pikachu/phpmyadmin \
    && rm /tmp/pikachu/$PHPMYADMIN_FILENAME.zip \
    && mv /tmp/pikachu /var/www/html \
    && mv /var/www/html/phpmyadmin/config.sample.inc.php /var/www/html/phpmyadmin/config.inc.php \
    && sed -i '/AllowNoPassword/s/false/true/g' /var/www/html/phpmyadmin/config.inc.php \
    && echo "\$cfg['Servers'][\$i]['password']=root;" >> /var/www/html/phpmyadmin/config.inc.php \
    && mv /usr/local/etc/php/php.ini-production /usr/local/etc/php/php.ini \
    && sed -i 's/display_startup_errors = Off/display_startup_errors = On/' /usr/local/etc/php/php.ini \
    && sed -i 's/allow_url_include = Off/allow_url_include = On/' /usr/local/etc/php/php.ini \
    && sed -i 's/allow_url_fopen = Off/allow_url_fopen = On/' /usr/local/etc/php/php.ini \
    && sed -i 's/display_errors = Off/display_errors = On/' /usr/local/etc/php/php.ini \
    && chown -R www-data:www-data /var/www/html
