FROM base_nginx_php_74_atheos_judge

COPY files /tmp/files

RUN mv /tmp/files/flag.sh /flag.sh && \
    mv /tmp/files/judge.py /judge.py && \
    mv /tmp/files/html/* /var/www/html && \
    mv /tmp/files/html/.flag.php /var/www/html && \
    mv /tmp/files/html/.hint.txt /var/www/html
