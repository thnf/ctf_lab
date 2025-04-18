#!/bin/sh
sed -i "s/moectf{test}/$GZCTF_FLAG/g" /tmp/flag

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag