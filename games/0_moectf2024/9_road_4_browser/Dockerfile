FROM base_nginx_php_74

COPY src /tmp

RUN mv /tmp/html/* /var/www/html && \
    chown -R www-data:www-data /var/www/html && \
    mv /tmp/flag.sh /flag.sh && \
    mv /tmp/fake_flag /flag