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
        echo "Docker服务尚未启动，等待0.1秒..."
        sleep 0.1
    fi
done

# 在docker服务启动好后，运行run.sh
# 工作目录为/app
if [ -f /app/run.sh ]; then
    cd /app/
    chmod +x run.sh
    ./run.sh
fi

tail -f /dev/null
