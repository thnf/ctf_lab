#!/bin/sh


echo $GZCTF_FLAG > /flag

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag

rm -f /flag.sh
