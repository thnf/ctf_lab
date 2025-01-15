#!/bin/sh

randomNum=0
genRandomNum() {
    min=$1
    max=$2
    randomNum=$((min + RANDOM % (max - min + 1)))
}

genRandomNum 8000 65535
WEB_PORT=$randomNum

cd web_for_0_source_0_nmap
docker build --build-arg WEB_PORT=$WEB_PORT -t web_for_0_source_0_nmap .
cd ..

docker compose up -d
