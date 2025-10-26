# nginx-dep-task/Dockerfile
FROM nginx:stable-alpine3.21

# Copy in our Nginx configs
COPY etc/nginx/nginx.conf /etc/nginx/nginx.conf

# COPY etc/nginx/conf.d/demoserver.conf  /etc/nginx/conf.d/demoserver.conf 
# Copy only our demoserver as the default site to avoid duplicate server blocks
COPY etc/nginx/conf.d/demoserver.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
