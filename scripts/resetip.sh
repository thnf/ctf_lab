#!/bin/bash
# 这个脚本用来获取learnctf官方提供的虚拟机的IP地址

# 获取virtualbox中ensp8网卡的IPv4地址
IP_ADDR=$(ip -4 addr show enp0s8 2>/dev/null | grep -oP '(?<=inet\s)\d+(\.\d+){3}/\d+' | cut -d '/' -f 1)

# 获取vmware中ens34网卡的IPv4地址
if [ -z "$IP_ADDR" ]; then
    IP_ADDR=$(ip -4 addr show ens34 2>/dev/null| grep -oP '(?<=inet\s)\d+(\.\d+){3}/\d+' | cut -d '/' -f 1)
fi

# 获取vmware中ens33网卡的IPv4地址
if [ -z "$IP_ADDR" ]; then
    IP_ADDR=$(ip -4 addr show ens33 2>/dev/null| grep -oP '(?<=inet\s)\d+(\.\d+){3}/\d+' | cut -d '/' -f 1)
fi

# 检查是否获取到IP地址
if [ -n "$IP_ADDR" ]; then
    echo "IP detected: $IP_ADDR"
    echo 'use detected IP...'
    sed -i "s/\"PublicEntry\": \".*\",/\"PublicEntry\": \"$IP_ADDR\",/" ~/ctf_server/appsettings.json
    echo 'restart...'
    cd ~/ctf_server
    docker compose restart
    echo "done! please visit http://$IP_ADDR"
else
    echo "IP not detected!"
fi
