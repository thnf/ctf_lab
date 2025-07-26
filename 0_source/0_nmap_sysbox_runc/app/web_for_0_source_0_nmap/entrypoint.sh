sed -i "s/80;/$WEB_PORT;/" /etc/nginx/conf.d/default.conf
nginx &
tail -f /dev/null
