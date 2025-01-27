MODULE_NAME=php_ext_mysql && \
MODULE_TMP_DIR=/tmp/modules/$MODULE_NAME && \
docker-php-source extract && \
docker-php-ext-install pdo_mysql mysqli && \
docker-php-source delete && \
mv $MODULE_TMP_DIR/conf/docker-php-ext-mysqli.ini /usr/local/etc/php/conf.d && \
mv $MODULE_TMP_DIR/conf/docker-php-ext-pdo_mysql.ini /usr/local/etc/php/conf.d
