FROM base_nginx_php_84_gd_mysql

ENV RECORD_NGINX_LOG=0

LABEL Author="xiangxw <xiangxw5689@126.com>"
LABEL Blog="https://learnctf.top"

COPY ./dvwa /tmp/dvwa
RUN rm -rf /var/www/html \
    && mv /tmp/dvwa /var/www/html \
    && mv /usr/local/etc/php/php.ini-production /usr/local/etc/php/php.ini \
    && sed -i 's/allow_url_include = Off/allow_url_include = On/' /usr/local/etc/php/php.ini \
    && sed -i 's/display_errors = Off/display_errors = On/' /usr/local/etc/php/php.ini \
    && sed -i 's/display_startup_errors = Off/display_startup_errors = On/' /usr/local/etc/php/php.ini \
    && chown -R www-data:www-data /var/www/html
