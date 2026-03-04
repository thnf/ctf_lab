FROM alpine:3.21
COPY files /tmp/files
RUN mv /tmp/files/entrypoint.sh / && chmod +x /entrypoint.sh && \
    mv /tmp/files/flag.sh / && \
    mkdir -p /etc/docker/ && \
    mv /tmp/files/daemon.json /etc/docker/daemon.json && \
    sed -i 's/dl-cdn.alpinelinux.org/mirrors.tuna.tsinghua.edu.cn/g' /etc/apk/repositories && \
    apk update && apk add --no-cache docker docker-compose curl && \
    mv /tmp/files/about_to_destroy /about_to_destroy && \
    chmod +x /about_to_destroy
CMD ["/entrypoint.sh"]
