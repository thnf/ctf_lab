#!/bin/sh
mv /tmp/modules/base/flag.sh / && \
mv /tmp/modules/base/about_to_destroy / && \
chmod +x /about_to_destroy && \
mv /tmp/modules/base/base_entrypoint /usr/local/bin && \
chmod +x /usr/local/bin/base_entrypoint
