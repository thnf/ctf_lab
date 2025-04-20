apk add --update --no-cache openjdk8-jre-base && \
adduser -D tomcat && \
cd /home/tomcat/ && \
curl -O https://mirrors.tuna.tsinghua.edu.cn/apache/tomcat/tomcat-9/v9.0.104/bin/apache-tomcat-9.0.104.tar.gz && \
mkdir -p /home/tomcat/tomcat && \
tar xvzf apache-tomcat-9.0.104.tar.gz --strip-components 1 --directory /home/tomcat/tomcat && \
rm -rf apache-tomcat-9.0.104.tar.gz && \
chmod -R 755 /home/tomcat/tomcat && \
chown -R tomcat:tomcat /home/tomcat/tomcat
