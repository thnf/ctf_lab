PHPMYADMIN_TMP_DIR=/tmp/modules/phpmyadmin && \
mv $PHPMYADMIN_TMP_DIR/phpmyadmin /var/www/html && \
chown -R www-data:www-data /var/www/html
