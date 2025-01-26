#!/bin/sh

CONF_DIR=/usr/local/share/modules/nginx/conf
if [ $RECORD_NGINX_LOG -eq 1 ]; then
    SERVER_CONF_PATH=$CONF_DIR/nginx_server_with_log.conf
else
    SERVER_CONF_PATH=$CONF_DIR/nginx_server_without_log.conf
fi

sed -i "s/ADDITION_INDEX_FILES/$NGINX_CONF_ADDITION_INDEX_FILES/" $SERVER_CONF_PATH
if [ -n "$NGINX_CONF_ADDITION_SERVER_CONTENT_FILE" -a -f $NGINX_CONF_ADDITION_SERVER_CONTENT_FILE ]; then
    sed -i "/ADDITION_CONF/r $NGINX_CONF_ADDITION_SERVER_CONTENT_FILE" $SERVER_CONF_PATH
fi
sed -i "/ADDITION_CONF/d" $SERVER_CONF_PATH
sed -i "s|NGINX_CONF_PATH|$SERVER_CONF_PATH|" /etc/nginx/nginx.conf
