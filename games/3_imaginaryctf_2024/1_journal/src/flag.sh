#!/bin/sh

filename=/fl0g-`tr -dc A-Za-z0-9 < /dev/urandom | head -c 20`.txt
echo $GZCTF_FLAG > $filename
export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag