set -euo pipefail

mv /app/run.sh.bak /app/run.sh

apk add --no-cache python3

cd /app/web1_for_8_xxe_4_xxe/
ln -s ../modules modules
python3 modules/init.py
docker build -t web1_for_8_xxe_4_xxe --build-context modules=modules .

cd /app/web2_for_8_xxe_4_xxe/
ln -s ../modules modules
python3 modules/init.py
docker build -t web2_for_8_xxe_4_xxe --build-context modules=modules .

apk del --purge python3
