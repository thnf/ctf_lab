#!/bin/sh
echo $GZCTF_FLAG > /home/ctf/flag
export GZCTF_FLAG=notflag
GZCTF_FLAG=notflag
chown root:ctf /home/ctf/flag
chmod 750 /home/ctf/flag
/etc/init.d/xinetd start
sleep infinity
