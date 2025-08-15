FROM php:7.3-fpm-alpine
COPY ./html /var/www/html
RUN sed -i 's/dl-cdn.alpinelinux.org/mirrors.tuna.tsinghua.edu.cn/g' /etc/apk/repositories \
    && docker-php-source extract \
    && docker-php-ext-install pdo_mysql mysqli \
    && docker-php-source delete \
    && chown -R www-data:www-data /var/www/html
