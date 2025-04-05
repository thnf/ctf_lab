#!/bin/sh
# install curl for nginx log file upload
apk add --update --no-cache nginx-mod-http-lua curl && \
mkdir -p /run/nginx && \
TMP_DIR=/tmp/modules/nginx && \
TMP_CONF_DIR=$TMP_DIR/conf && \
CONF_DIR=/usr/local/share/modules/nginx/conf/ && \
mkdir -p $CONF_DIR && \
mv $TMP_CONF_DIR/nginx.conf /etc/nginx/nginx.conf && \
mv $TMP_CONF_DIR/nginx_server_with_log.conf $CONF_DIR && \
mv $TMP_CONF_DIR/nginx_server_without_log.conf $CONF_DIR && \
mv $TMP_CONF_DIR/default_location.conf $CONF_DIR && \
mkdir -p /var/www/html && \
mv $TMP_DIR/html/* /var/www/html/
