#!/bin/bash
sudo rm -f ../ctf_server/data/learnctf/id
dd if=/dev/zero of=empty status=progress bs=1M; rm empty
