set -euo pipefail

mv /app/run.sh.bak /app/run.sh

echo 'load images...'
docker load -i /app/images.tar
rm -f /app/images.tar
echo 'load images done'

cd /app/web1_for_8_xxe_4_xxe/
docker build -t web1_for_8_xxe_4_xxe .

cd /app/web2_for_8_xxe_4_xxe/
docker build -t web2_for_8_xxe_4_xxe .
