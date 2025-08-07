FROM php:5.6-apache

MAINTAINER c0ny1 <root@gv7.me>
ENV LC_ALL C.UTF-8
ENV TZ=Asia/Shanghai

COPY _files /tmp/

# config apache && php
RUN cp /tmp/docker-php.conf /etc/apache2/conf-available/docker-php.conf &&\
    cp /tmp/php.ini /usr/local/etc/php/ &&\
    cp /tmp/php.ini /usr/local/etc/php/conf.d/

# install git && php ext
RUN mv /tmp/sources.list /etc/apt/sources.list && \
    apt-get update && \
    apt-get install -y --allow-unauthenticated libgd-dev &&\
    apt-get install -y --allow-unauthenticated git &&\
    docker-php-ext-install gd &&\
    docker-php-ext-enable gd &&\
    docker-php-ext-install exif &&\
    docker-php-ext-enable exif &&\
    mv /tmp/flag.sh /flag.sh &&\
    mv /tmp/docker-php-entrypoint /usr/local/bin/docker-php-entrypoint &&\
    echo '<?php phpinfo();' > /var/www/html/index.php &&\
    chown -R www-data:www-data /var/www/html &&\
    chmod +x /usr/local/bin/docker-php-entrypoint &&\
    rm -rf /tmp/*

WORKDIR /var/www/html
EXPOSE 80
CMD ["/bin/bash", "-c", "docker-php-entrypoint"]
