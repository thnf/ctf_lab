#!/bin/sh

su node -c "cd && cd code-server && npx code-server --auth=none --locale=zh-cn --disable-update-check /var/www/html &"
#cd /home/node/code-server && npx code-server --auth=none --locale=zh-cn --disable-update-check /var/www/html &

# TODO 修改数据库中的 FLAG 

export GZCTF_FLAG=not_flag
GZCTF_FLAG=not_flag

rm -f /flag.sh
