FROM alpine

# alpine mirror
ARG ALPINE_MIRROR=mirrors.ustc.edu.cn
ENV ALPINE_MIRROR=$ALPINE_MIRROR

# record nginx log
ARG RECORD_NGINX_LOG=1
ENV RECORD_NGINX_LOG=$RECORD_NGINX_LOG

# nginx log upload url
ARG NGINX_LOG_UPLOAD_URL=http://172.20.0.1:8000/ctf
ENV NGINX_LOG_UPLOAD_URL=$NGINX_LOG_UPLOAD_URL

# addition index files in nginx conf
ARG NGINX_CONF_ADDITION_INDEX_FILES=
ENV NGINX_CONF_ADDITION_INDEX_FILES=$NGINX_CONF_ADDITION_INDEX_FILES

# addition server content file in nginx conf
ARG NGINX_CONF_ADDITION_SERVER_CONTENT_FILE=
ENV NGINX_CONF_ADDITION_SERVER_CONTENT=$NGINX_CONF_ADDITION_SERVER_CONTENT_FILE

COPY modules/alpine /tmp/modules/alpine/
COPY modules/base /tmp/modules/base/
COPY modules/nginx /tmp/modules/nginx/
RUN source /tmp/modules/alpine/build.sh && \
    mkdir -p /usr/local/share/modules/alpine && \
    source /tmp/modules/base/build.sh && \
    mkdir -p /usr/local/share/modules/base && \
    source /tmp/modules/nginx/build.sh && \
    mkdir -p /usr/local/share/modules/nginx && \
    mv /tmp/modules/nginx/pre_flag.sh /usr/local/share/modules/nginx && \
    mv /tmp/modules/nginx/run.sh /usr/local/share/modules/nginx && \
    rm -rf /tmp/modules
ENTRYPOINT ["/usr/local/bin/base_entrypoint"]

WORKDIR /var/www/html
EXPOSE 80
