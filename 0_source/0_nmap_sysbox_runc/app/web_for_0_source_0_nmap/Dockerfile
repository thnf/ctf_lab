FROM alpine:3.19
COPY files /tmp/files
RUN sed -i 's/dl-cdn.alpinelinux.org/mirrors.tuna.tsinghua.edu.cn/g' /etc/apk/repositories && \
    apk update && apk add nginx && \
    mv /tmp/files/entrypoint.sh /entrypoint.sh && chmod +x /entrypoint.sh && \
    sed -i 's/worker_processes  auto/worker_processes  1/' /etc/nginx/nginx.conf && \
    mv /tmp/files/default.conf /etc/nginx/http.d/default.conf
CMD ["/entrypoint.sh"]
