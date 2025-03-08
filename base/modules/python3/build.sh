apk add --update --no-cache python3 py3-pip && \
find /usr/lib/python* -name "EXTERNALLY-MANAGED" | xargs -I {} mv {} {}.bak && \
adduser -D python && \
pip config set global.index-url $PIP_MIRROR && \
pip config set install.trusted-host $PIP_MIRROR_HOST
