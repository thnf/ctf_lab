set -euo pipefail

cd images/ttyd_for_0_source_0_nmap/
docker build -t ttyd_for_0_source_0_nmap .
cd -

cd images/web_for_0_source_0_nmap/
docker build -t web_for_0_source_0_nmap .
cd -

docker save -o app/images.tar ttyd_for_0_source_0_nmap web_for_0_source_0_nmap

docker build -t 0_source_0_nmap_sysbox_runc .
