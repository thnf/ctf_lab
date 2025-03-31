FROM base_docker_compose_app
COPY ./app /app            
RUN mv /app/flag.sh /flag.sh && \
    mv /app/about_to_destroy /about_to_destroy && \
    chmod +x /about_to_destroy && \
    apk add curl
