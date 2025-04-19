FROM base_nginx_flask

COPY src /home/python/app

RUN chown -R python:python /home/python/app && \
    mv /home/python/app/flag.sh /flag.sh