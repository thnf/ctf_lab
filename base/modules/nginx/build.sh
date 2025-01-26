#!/bin/sh
# install curl for nginx log file upload
apk add --update --no-cache nginx-mod-http-lua curl && \
CONF_DIR=/usr/local/share/modules/nginx/conf/ && \
mkdir -p $CONF_DIR && \
mv /tmp/modules/nginx/conf/nginx.conf /etc/nginx/nginx.conf && \
mv /tmp/modules/nginx/conf/nginx_server_with_log.conf $CONF_DIR && \
mv /tmp/modules/nginx/conf/nginx_server_without_log.conf $CONF_DIR
