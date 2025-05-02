FROM base_nginx_flask
COPY app /home/python/app
RUN chown -R python:python /home/python/app && \
    mv /home/python/app/flag.sh /flag.sh && \
    apk add --no-cache bash