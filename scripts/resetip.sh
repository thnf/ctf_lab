#!/bin/bash

# 获取ensp8网卡的IPv4地址
IP_ADDR=$(ip -4 addr show enp0s8 | grep -oP '(?<=inet\s)\d+(\.\d+){3}/\d+' | cut -d '/' -f 1)

# 检查是否获取到IP地址
if [ -n "$IP_ADDR" ]; then
    echo "识别到IP地址是: $IP_ADDR"
    echo '使用识别到的IP...'
    sed -i "s/192.168.56.101/$IP_ADDR/" ~/ctf_server/appsettings.json
    echo '重启CTF平台...'
    cd ~/ctf_server
    docker compose restart
    echo "完成！稍候请访问CTF平台: http://$IP_ADDR"
else
    echo "未能识别到IP地址，退出程序"
fi
