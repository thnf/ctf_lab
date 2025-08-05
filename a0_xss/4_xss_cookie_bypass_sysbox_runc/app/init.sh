set -euo pipefail

mv /app/flag.sh /flag.sh
mv /app/run.sh.bak /app/run.sh

echo 'load images...'
docker load -i /app/images.tar
echo 'done'

cd /app/web_for_a0_xss_4_xss_cookie_bypass
docker build -t web_for_a0_xss_4_xss_cookie_bypass .

cd /app/xssbot_for_a0_xss_4_xss_cookie_bypass
docker build -t xssbot_for_a0_xss_4_xss_cookie_bypass .

