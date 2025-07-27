FROM alpine:3.21.2
COPY files /tmp/files
RUN sed -i 's/dl-cdn.alpinelinux.org/mirrors.ustc.edu.cn/g' /etc/apk/repositories && \
    apk update && apk add nmap curl && \
    mv /tmp/files/entrypoint.sh / && chmod +x /entrypoint.sh && \
    mv /tmp/files/ttyd / && chmod +x /ttyd && \
    echo 'cat /hint.txt 2>/dev/null' >> /root/.profile
CMD ["/entrypoint.sh"]
