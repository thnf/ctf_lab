mv /app/flag.sh /flag.sh
chmod +x /flag.sh
mv /app/run.sh.bak /app/run.sh

cd /app/web_for_0_source_0_nmap/
docker build -t web_for_0_source_0_nmap .

cd /app/ttyd_for_0_source_0_nmap/
docker build -t ttyd_for_0_source_0_nmap .
