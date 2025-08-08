FROM alpine:3.21.2
COPY files /tmp/files
RUN sed -i 's/dl-cdn.alpinelinux.org/mirrors.tuna.tsinghua.edu.cn/g' /etc/apk/repositories && \
    apk update && apk add nmap curl && \
    mv /tmp/files/entrypoint.sh / && chmod +x /entrypoint.sh && \
    arch="$(uname -m)" && \
    case "${arch}" in \
        x86_64) cp /tmp/files/ttyd.x86_64 /ttyd ;; \
        aarch64) cp /tmp/files/ttyd.aarch64 /ttyd ;; \
        *) echo "Unsupported architecture: ${arch}" && exit 1 ;; \
    esac && \
    chmod +x /ttyd && \
    echo 'cat /hint.txt 2>/dev/null' >> /root/.profile
CMD ["/entrypoint.sh"]
