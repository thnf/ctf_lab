apk add --update --no-cache py3-flask && \
adduser -D web && \
FLASK_TMP_DIR=/tmp/modules/flask && \
FLASK_SHARE_DIR=/usr/local/share/modules/flask && \
mkdir -p $FLASK_SHARE_DIR && \
mv $FLASK_TMP_DIR/run.sh $FLASK_SHARE_DIR
