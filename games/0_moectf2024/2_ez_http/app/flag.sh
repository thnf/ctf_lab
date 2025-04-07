#!/bin/sh

sed -i "s/moectf{testflag}/$GZCTF_FLAG/" /var/www/html/index.php
GZCTF_FLAG=not_flag
export GZCTF_FLAG=not_flag