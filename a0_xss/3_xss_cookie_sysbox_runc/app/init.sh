set -euo pipefail

mv /app/flag.sh /flag.sh
mv /app/run.sh.bak /app/run.sh

echo 'load images...'
docker load -i /app/images.tar
rm -f /app/images.tar
echo 'done'

cd /app/web_for_a0_xss_3_xss_cookie/
docker build -t web_for_a0_xss_3_xss_cookie .

cd /app/xssbot_for_a0_xss_3_xss_cookie/
docker build -t xssbot_for_a0_xss_3_xss_cookie .

