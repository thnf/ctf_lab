#!/bin/sh

if [ -f /flag.sh ]; then
    . /flag.sh &>/var/log/flag.log
    rm -f /flag.sh
fi

rm -f /var/run/docker.pid
rm -f /run/docker/containerd/containerd.pid
dockerd --config-file=/etc/docker/daemon.json &> /var/log/dockerd.log &
while true; do
    # 使用docker ps命令检查是否有容器正在运行
    # 如果docker ps命令的输出不为空，说明Docker服务已经启动
    if docker ps > /dev/null 2>&1; then
        echo "Docker服务已经启动。"
        break
    else
        echo "Docker服务尚未启动，等待1秒..."
        sleep 1
    fi
done

# 检查是否镜像是否已经准备好好
if [ -f /app/prepared ]; then
    cd /app/
    docker compose up -d
fi

tail -f /dev/null
