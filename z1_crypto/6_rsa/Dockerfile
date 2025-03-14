FROM base_flask

COPY app /home/python/app
RUN chown -R python:python /home/python/app && \
    pip install pycryptodome cryptography
