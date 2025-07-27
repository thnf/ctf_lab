FROM alpine:3.22
COPY entrypoint.sh /entrypoint.sh
RUN sed -i 's/dl-cdn.alpinelinux.org/mirrors.ustc.edu.cn/g' /etc/apk/repositories && \
    apk update && apk add nginx && \
    sed -i 's/worker_processes  auto/worker_processes  1/' /etc/nginx/nginx.conf
CMD ["/entrypoint.sh"]
