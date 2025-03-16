FROM base_flask_gmpy2

COPY app /home/python/app
RUN chown -R python:python /home/python/app && \
    pip install pycryptodome
