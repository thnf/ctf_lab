FROM base_nginx_flask

COPY webapp/ /home/python/app/
RUN mv /home/python/app/fake_flag /flag && \
    chown -R python:python /home/python/app && \
    mv /home/python/app/flag.sh /flag.sh