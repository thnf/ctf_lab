#!/bin/sh

CONF_DIR=/usr/local/share/modules/nginx/conf
if [ $RECORD_NGINX_LOG -eq 1 ]; then
    SERVER_CONF_PATH=$CONF_DIR/nginx_server_with_log.conf
else
    SERVER_CONF_PATH=$CONF_DIR/nginx_server_without_log.conf
fi

sed -i "s/ADDITION_INDEX_FILES/$NGINX_CONF_ADDITION_INDEX_FILES/" $SERVER_CONF_PATH

if [ -n "$NGINX_CONF_ADDITION_SERVER_CONTENT_FILES" ]; then
    OLDIFS=$IFS
    IFS=';'
    for path in "$NGINX_CONF_ADDITION_SERVER_CONTENT_FILES"; do
        if [ -n "$path" ]; then
            sed -i "/ADDITION_CONF/r $path" $SERVER_CONF_PATH
        fi
    done
    IFS=$OLDIFS
fi
sed -i "/ADDITION_CONF/d" $SERVER_CONF_PATH

sed -i "s|NGINX_CONF_PATH|$SERVER_CONF_PATH|" /etc/nginx/nginx.conf
