#!/bin/bash
sed -i "s/moectf{test}/$GZCTF_FLAG/g" /flag
rm -rf /tmp/*
GZCTF_FLAG=not_flag
export GZCTF_FLAG=not_flag
