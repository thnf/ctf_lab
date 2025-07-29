set -euo pipefail

mv /app/run.sh.bak /app/run.sh

cd /app/src
docker build -t xssplatform .

docker pull nginx:1.26
docker pull mariadb:10.11.7
