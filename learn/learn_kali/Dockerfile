FROM kalilinux/kali-last-release:latest
ENV TIME_ZONE=Asia/Shanghai
WORKDIR /root
COPY ttyd.aarch64 /ttyd
COPY GitHack-py3.zip /root
COPY code_search.zip /root
COPY pydictor-master.zip /root
RUN apt update && apt -y install curl unzip inetutils-ping python3 python3-pip vim nmap python3-requests
RUN unzip GitHack-py3.zip -d GitHack-py3 && rm GitHack-py3.zip && \
    unzip code_search.zip && rm code_search.zip && \
    unzip pydictor-master.zip && rm pydictor-master.zip && \
    chmod +x /ttyd && \
    ln -sf /usr/share/zoneinfo/$TIME_ZONE /etc/localtime && echo $TIME_ZONE > /etc/timezone
CMD ["/ttyd", "-p", "80", "-W", "bash"]
