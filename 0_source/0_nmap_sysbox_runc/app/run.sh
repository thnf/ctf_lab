#!/bin/sh

randomNum=0
genRandomNum() {
    min=$1
    max=$2
    randomNum=$((min + RANDOM % (max - min + 1)))
}

genRandomNum 8000 65535
WEB_PORT=$randomNum

sed -i "s/WEB_PORT_TODO/$WEB_PORT/" compose.yml
docker load -i /app/images.tar
docker compose up -d
