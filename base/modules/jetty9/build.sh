apk add --update --no-cache openjdk8-jre-base bash && \
adduser -D jetty && \
cd /home/jetty/ && \
curl -O https://repo1.maven.org/maven2/org/eclipse/jetty/jetty-distribution/9.4.57.v20241219/jetty-distribution-9.4.57.v20241219.tar.gz && \
mkdir -p /home/jetty/jetty && \
tar xvf jetty-distribution-9.4.57.v20241219.tar.gz --strip-components 1 --directory /home/jetty/jetty && \
rm -rf jetty-distribution-9.4.57.v20241219.tar.gz && \
chmod -R 755 /home/jetty/jetty && \
chown -R jetty:jetty /home/jetty/jetty
