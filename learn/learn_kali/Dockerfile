FROM kalilinux/kali-last-release:latest
ENV TIME_ZONE=Asia/Shanghai
WORKDIR /root
RUN apt update && apt -y install curl unzip inetutils-ping python3 python3-pip vim nmap python3-requests
COPY files /tmp/files
RUN mv /tmp/files/GitHack-py3.zip ./ && unzip GitHack-py3.zip -d GitHack-py3 && rm GitHack-py3.zip && \
    mv /tmp/files/code_search.zip ./ && unzip code_search.zip && rm code_search.zip && \
    mv /tmp/files/pydictor-master.zip ./ && unzip pydictor-master.zip && rm pydictor-master.zip && \
    mv /tmp/files/GitHacker.zip ./ && unzip GitHacker.zip && rm GitHacker.zip && \
    mv /tmp/files/ttyd.aarch64 /ttyd && chmod +x /ttyd && \
    ln -sf /usr/share/zoneinfo/$TIME_ZONE /etc/localtime && echo $TIME_ZONE > /etc/timezone
CMD ["/ttyd", "-p", "80", "-W", "bash"]
