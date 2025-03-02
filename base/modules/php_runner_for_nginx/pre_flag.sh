#!/bin/sh
sed -i "s/EXTENSIONS_TODO/$NGINX_PHP_EXTENSIONS/" /usr/local/share/modules/php_runner_for_nginx/conf/nginx_php.conf
echo "security.limit_extensions = $PHP_LIMIT_EXTENSIONS" >> /usr/local/etc/php-fpm.d/www.conf
