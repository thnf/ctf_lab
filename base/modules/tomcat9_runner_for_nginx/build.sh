#!/bin/sh

MODULE_NAME=tomcat9_runner_for_nginx && \
MODULE_SHARE_DIR=/usr/local/share/modules/$MODULE_NAME && \
MODULE_TMP_DIR=/tmp/modules/$MODULE_NAME && \
mkdir -p $MODULE_SHARE_DIR && \
mv $MODULE_TMP_DIR/conf $MODULE_SHARE_DIR
