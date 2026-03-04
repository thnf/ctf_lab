set -euo pipefail

mv /app/run.sh.bak /app/run.sh

echo 'load images...'
docker load -i /app/images.tar
echo 'load images done'
