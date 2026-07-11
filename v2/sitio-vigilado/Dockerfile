FROM nginxinc/nginx-unprivileged:1.29-alpine
COPY --chown=101:101 nginx.conf /etc/nginx/conf.d/default.conf
COPY --chown=101:101 index.html health.html /usr/share/nginx/html/
EXPOSE 8080
