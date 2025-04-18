# 从本地访问
sed -i 's/\$host/127.0.0.1/g' /usr/local/share/modules/flask_runner_for_nginx/conf/nginx_flask.conf

sed -i "s/moectf{test}/$GZCTF_FLAG/g" /home/python/app/flag

export GZCTF_FLAG=fake_flag
GZCTF_FLAG=fake_flag