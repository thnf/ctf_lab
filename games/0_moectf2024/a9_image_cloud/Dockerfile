FROM base_nginx_flask
COPY src /home/python/app
RUN pip install --no-cache-dir requests Pillow && \
    chown -R python:python /home/python/app && \
    mv /home/python/app/flag.sh /flag.sh
CMD ["sh", "-c", "python init.py && python app.py & python app2.py"]
