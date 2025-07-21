#!/bin/sh
file_path="/var/log/nginx/access.gz"
if [ -f "$file_path" ]; then
    upload_url="$NGINX_LOG_UPLOAD_URL?gameId=$GAME_ID&challengeId=$CHALLENGE_ID&userId=$GZCTF_USER_ID"
    #curl -X POST -F "log=@$file_path" "$upload_url"
fi
