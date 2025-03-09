apk add --update --no-cache --virtual .build-deps gcc musl-dev python3-dev gmp-dev mpfr-dev mpc1-dev && \
pip install gmpy2 && \
apk del .build-deps && \
apk add --update --no-cache gmp mpfr4 mpc1
