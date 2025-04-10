#!/bin/sh

echo "$GZCTF_FLAG" >> /etc/passwd
export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag
