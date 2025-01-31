#!/bin/sh

MODULE_NAME=php_runner_for_nginx && \
MODULE_SHARE_DIR=/usr/local/share/modules/$MODULE_NAME && \
MODULE_TMP_DIR=/tmp/modules/$MODULE_NAME && \
rm -f /var/www/html/index.html /var/www/html/index.htm && \
mv $MODULE_TMP_DIR/html/* /var/www/html/ && \
chown -R www-data:www-data /var/www/html && \
mkdir -p $MODULE_SHARE_DIR && \
mv $MODULE_TMP_DIR/conf $MODULE_SHARE_DIR
