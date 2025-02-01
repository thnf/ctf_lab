#!/bin/sh
apk add --update --no-cache python3 py3-requests && \
JUDGE_TMP_DIR=/tmp/modules/judge && \
JUDGE_SHARE_DIR=/usr/local/share/modules/judge && \
mkdir -p $JUDGE_SHARE_DIR && \
mv $JUDGE_TMP_DIR/judge_server.py $JUDGE_SHARE_DIR
