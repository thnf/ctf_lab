#!/bin/bash
sudo rm -f ~/ctf_server/data/learnctf/id
rm -f ~/ctf_lab/*.tar.xz
echo 'docker clean...'
docker system prune -f
echo 'disk clean ...'
dd if=/dev/zero of=empty status=progress bs=1M; rm empty
