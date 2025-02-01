#!/bin/sh
JUDGE_SHARE_DIR=/usr/local/share/modules/judge
echo -e $GZCTF_FLAG | python3 $JUDGE_SHARE_DIR/judge_server.py > /var/log/judge_server.log 2>&1 &
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
