FROM kalilinux/kali-last-release:latest
ENV TIME_ZONE=Asia/Shanghai
WORKDIR /root
RUN sed -i "s@http://http.kali.org/kali@http://mirrors.tuna.tsinghua.edu.cn/kali@g" /etc/apt/sources.list && \
    wget https://archive.kali.org/archive-key.asc && \
    apt-key add archive-key.asc && \
    apt update && apt -y install curl unzip inetutils-ping python3 python3-pip vim nmap git lrzsz micro nano netcat-openbsd iproute2
COPY files /tmp/files
RUN pip3 config set global.index-url https://mirrors.aliyun.com/pypi/simple/ && \
    pip3 install --break-system-packages requests && \
    mv /tmp/files/GitHack-py3.zip ./ && unzip GitHack-py3.zip -d GitHack-py3 && rm GitHack-py3.zip && \
    mv /tmp/files/code_search.zip ./ && unzip code_search.zip && rm code_search.zip && \
    mv /tmp/files/pydictor-master.zip ./ && unzip pydictor-master.zip && rm pydictor-master.zip && \
    mv /tmp/files/git-dumper-master.zip ./ && unzip git-dumper-master.zip && rm git-dumper-master.zip && \
    mv /tmp/files/sqlmap-1.9.2-15-gefd5e2b.zip ./ && unzip sqlmap-1.9.2-15-gefd5e2b.zip && rm sqlmap-1.9.2-15-gefd5e2b.zip && \
    cd git-dumper-master && pip3 install --break-system-packages -r requirements.txt && cd .. && \
    arch="$(dpkg --print-architecture)" && \
    arch="${arch##*-}" && \
    case "${arch}" in \
        amd64) cp /tmp/files/ttyd.x86_64 /ttyd ;; \
        arm64) cp /tmp/files/ttyd.aarch64 /ttyd ;; \
        *) echo "Unsupported architecture: ${arch}" && exit 1 ;; \
    esac && \
    chmod +x /ttyd && \
    ln -sf /usr/share/zoneinfo/$TIME_ZONE /etc/localtime && echo $TIME_ZONE > /etc/timezone && \
    mv /tmp/files/hint.txt ~/hint.txt && \
    echo 'cat ~/hint.txt'>> ~/.bashrc && \
    echo 'alias hint="cat ~/hint.txt"'>> ~/.bashrc
CMD ["/ttyd", "-p", "80", "-W", "-t", "enableZmodem=true", "bash"]
