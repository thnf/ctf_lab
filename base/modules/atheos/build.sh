echo 'need php-fpm' && php-fpm --version && \
ATHEOS_TMP_DIR=/tmp/modules/atheos && \
mv $ATHEOS_TMP_DIR/Atheos-601 /var/www/html/atheos && \
chown -R www-data:www-data /var/www/html/atheos && \
apk add --update --no-cache libzip-dev && \
docker-php-ext-install zip && \
apk del libzip-dev
