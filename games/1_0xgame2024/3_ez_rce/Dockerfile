FROM base_nginx_flask

COPY app /home/python/app

RUN mv /home/python/app/flag.sh /flag.sh && \
    chown -R python:python /home/python/app && \
    apk add --no-cache bc
