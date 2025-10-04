set -euo pipefail

mv /app/flag.sh /flag.sh
chmod +x /flag.sh
mv /app/run.sh.bak /app/run.sh

echo 'load images ...'
docker load -i /app/images.tar
echo 'done'
