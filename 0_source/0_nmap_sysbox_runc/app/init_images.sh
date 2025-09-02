#!/bin/sh
cd web_for_0_source_0_nmap/ && \
docker build -t web_for_0_source_0_nmap . \
cd .. && \
cd ttyd_for_0_source_0_nmap/ && \
docker build -t ttyd_for_0_source_0_nmap .
