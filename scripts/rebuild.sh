#!/bin/bash
set -euo pipefail

# 备份文件
echo '正在备份文件'
if [ -f ~/ctf_lab/port.txt ]; then cp -f ~/ctf_lab/port.txt ~; fi
if [ -f ~/ctf_lab/serverdir.txt ]; then cp -f ~/ctf_lab/serverdir.txt ~; fi
if [ -f ~/ctf_lab/allimages.txt ]; then cp -f ~/ctf_lab/allimages.txt ~; fi

# 删除旧代码
echo '正在删除旧代码'
rm -rf ctf_lab
rm -rf mygzctf

# 下载最新代码
echo '下载新代码...'
cd ~
git clone --depth=1 --recursive --shallow-submodules https://gitee.com/xiangxw/ctf_lab.git
git clone --depth=1 https://gitee.com/xiangxw/mygzctf.git

# 恢复备份文件
echo '恢复备份文件...'
if [ -f ~/port.txt ]; then cp ~/port.txt ~/ctf_lab; fi
if [ -f ~/serverdir.txt ]; then cp ~/serverdir.txt ~/ctf_lab; fi
if [ -f ~/allimages.txt ]; then cp ~/allimages.txt ~/ctf_lab; fi
ln -s ../download ctf_lab/download
cp ~/ctf_lab/scripts/rebuild.sh ~

# 构建
echo '构建中...'
cd ~/ctf_lab
./scripts/buildall.py
./scripts/buildmulticontainers.py

# 重启服务
echo '重启服务...'
cd ~/ctf_server
docker compose down
sleep 10
docker compose up -d
sleep 60

# 导入题库
echo '导入题库...'
cd ~/ctf_lab
./scripts/addall.py
