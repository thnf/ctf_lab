#!/bin/sh
echo $GZCTF_FLAG > /flag
export GZCTF_FLAG=no_flag
GZCTF_FLAG=no_flag
rm /flag.sh
