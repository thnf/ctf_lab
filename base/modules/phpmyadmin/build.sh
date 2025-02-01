PHPMYADMIN_TMP_DIR=/tmp/modules/phpmyadmin && \
mv $PHPMYADMIN_TMP_DIR/phpmyadmin /var/www/html/.phpmyadmin && \
chown -R www-data:www-data /var/www/html
