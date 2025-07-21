#!/bin/sh
echo $GZCTF_FLAG > /home/ctf/flag
GZCTF_FLAG=notflag
export GZCTF_FLAG=notflag
chown root:ctf /home/ctf/flag
chmow 750 /home/ctf/flag
/etc/init.d/xinetd start
sleep infinity
