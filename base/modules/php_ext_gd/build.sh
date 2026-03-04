apk add --update --no-cache libpng-dev jpeg-dev freetype-dev && \
docker-php-source extract && \
docker-php-ext-configure gd --with-jpeg --with-freetype
docker-php-ext-install gd && \
docker-php-source delete
