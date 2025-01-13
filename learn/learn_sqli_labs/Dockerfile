FROM base_image_nginx_mysql_php_73

LABEL Author="xiangxw <xiangxw5689@126.com>"
LABEL Blog="https://www.bilibili.com/video/BV1iu4m1w7CS/"

ENV RECORD_LOG=0

COPY ./files /tmp/
RUN rm -rf /var/www/html \
    && cp -rf /tmp/html /var/www/ \
    && mv /tmp/flag.sh /flag.sh \
    && sh -c 'mysqld_safe &' \
    && sleep 5s \
    && sed -i "s/$dbpass =''/$dbpass ='root'/" /var/www/html/sql-connections/db-creds.inc \
    && mysql -e "source /var/www/html/alldb.sql" -uroot -proot \
    && sed -i "s/index index.php/index index.php index.html/" /etc/nginx/nginx.conf \
    && sed -i "/server_name/ a\        absolute_redirect off;" /etc/nginx/nginx.conf \
    && sed -i "/server_name/ a\        port_in_redirect off;" /etc/nginx/nginx.conf \
    && mv /usr/local/etc/php/php.ini-production /usr/local/etc/php/php.ini \
    && sed -i 's/session.auto_start = 0/session.auto_start = 1/' /usr/local/etc/php/php.ini \
    && chown -R www-data:www-data /var/www/html

