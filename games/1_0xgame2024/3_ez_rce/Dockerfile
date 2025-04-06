FROM base_nginx_flask

COPY --chown=python:python app /home/python/app

RUN mv /home/python/app/flag.sh /flag.sh && \
    apk add --no-cache bc