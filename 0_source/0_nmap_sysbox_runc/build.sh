set -euo pipefail

IMAGE_NAME=0_source_0_nmap_sysbox_runc
CONTAINER_NAME=temp_container

echo 'save images ...'
docker save -o images.tar ttyd_for_0_source_0_nmap web_for_0_source_0_nmap
echo 'done'

docker build -t base_docker_compose_app_tmp .

docker rm -f $CONTAINER_NAME > /dev/null 2>&1

echo 正在启动容器...
docker run --runtime=sysbox-runc -d --name $CONTAINER_NAME -v ./images.tar:/app/images.tar:ro base_docker_compose_app_tmp
echo 容器已启动

echo 等待Docker守护进程启动...
sleep 5

docker exec $CONTAINER_NAME sh /app/init.sh

echo 正在提交容器为新镜像...
docker commit $CONTAINER_NAME $IMAGE_NAME
echo 镜像提交完成
echo $IMAGE_NAME

echo 正在清理临时容器...
docker stop $CONTAINER_NAME
docker rm -f $CONTAINER_NAME
rm -f images.tar
