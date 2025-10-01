FROM base_nginx_php_74_mysql

ENV RECORD_NGINX_LOG=0

LABEL Author="xiangxw <xiangxw5689@126.com>"
LABEL Blog="https://www.bilibili.com/video/BV1iu4m1w7CS/"

ENV RECORD_LOG=0
ENV NGINX_CONF_ADDITION_SERVER_CONTENT_FILES=$NGINX_CONF_ADDITION_SERVER_CONTENT_FILES;/usr/local/share/learn_sqli_labs/conf/addition.conf

COPY ./files /tmp/
RUN rm -rf /var/www/html \
    && cp -rf /tmp/html /var/www/ \
    && mv /tmp/flag.sh /flag.sh \
    && sh -c 'mysqld_safe &' \
    && sleep 15s \
    && sed -i "s/$dbpass =''/$dbpass ='root'/" /var/www/html/sql-connections/db-creds.inc \
    && mysql -e "source /var/www/html/alldb.sql" -uroot -proot \
    && mv /usr/local/etc/php/php.ini-production /usr/local/etc/php/php.ini \
    && sed -i 's/session.auto_start = 0/session.auto_start = 1/' /usr/local/etc/php/php.ini \
    && mkdir -p /usr/local/share/learn_sqli_labs/ \
    && mv /tmp/conf /usr/local/share/learn_sqli_labs/

