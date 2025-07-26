#!/bin/sh
sed -i "s/80;/$WEB_PORT;/" /etc/nginx/http.d/default.conf
nginx &
tail -f /dev/null
