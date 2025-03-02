# 可以配置nginx将多种后缀的文件发给php，以|分隔，如php|phtml|pht
ENV NGINX_PHP_EXTENSIONS=php
# 可以配置php-fpm接受多种后缀的文件，以空格分隔，如".php .phtml .pht"
ENV PHP_LIMIT_EXTENSIONS=".php"
ENV NGINX_CONF_ADDITION_INDEX_FILES=index.php
ENV NGINX_CONF_ADDITION_SERVER_CONTENT_FILES=$NGINX_CONF_ADDITION_SERVER_CONTENT_FILES;/usr/local/share/modules/php_runner_for_nginx/conf/nginx_php.conf
