set -euo pipefail

IMAGE_NAME=a0_xss_4_xss_cookie_bypass_sysbox_runc
CONTAINER_NAME=temp_container

echo 'save images...'
docker save -o images.tar web_for_a0_xss_4_xss_cookie_bypass xssbot_for_a0_xss_4_xss_cookie_bypass
echo 'done'

echo 'build temp image...'
docker build -t base_docker_compose_app_tmp .
echo 'done'

docker rm -f $CONTAINER_NAME > /dev/null 2>&1

echo 正在启动容器...
docker run --runtime=sysbox-runc -d --name $CONTAINER_NAME -v ./images.tar:/app/images.tar:ro base_docker_compose_app_tmp
echo 容器已启动

echo 等待Docker守护进程启动...
sleep 5

echo 'init...'
docker exec $CONTAINER_NAME sh /app/init.sh
echo 'init done'

echo 正在提交容器为新镜像...
docker commit $CONTAINER_NAME $IMAGE_NAME
echo 镜像提交完成:
echo $IMAGE_NAME

echo 正在清理临时容器...
docker stop $CONTAINER_NAME
docker rm -f $CONTAINER_NAME
rm -f images.tar
