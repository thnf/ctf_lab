randomStr="TODO"
function genRandomStr() {
    randomStr=$(cat /proc/sys/kernel/random/uuid  | md5sum |cut -c 1-9)
}

genRandomStr
PASSWORD="p${randomStr}"
echo "PASSWORD=$PASSWORD" >> /app/.env
docker compose up -d
