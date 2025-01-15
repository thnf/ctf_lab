FROM nginx:1.26.2-alpine
ARG WEB_PORT=80
RUN sed -i "s/80;/$WEB_PORT;/" /etc/nginx/conf.d/default.conf && \
    sed -i 's/worker_processes  auto/worker_processes  1/' /etc/nginx/nginx.conf
