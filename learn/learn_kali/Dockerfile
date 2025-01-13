FROM kalilinux/kali-last-release:latest
RUN apt update && apt -y install curl unzip inetutils-ping python3 python3-pip vim nmap python3-requests
WORKDIR /root
COPY ttyd.aarch64 /ttyd
RUN chmod +x /ttyd
COPY GitHack-py3.zip ./
RUN unzip GitHack-py3.zip -d GitHack-py3 && rm GitHack-py3.zip
COPY code_search.zip ./
RUN unzip code_search.zip && rm code_search.zip
COPY pydictor-master.zip ./
RUN unzip pydictor-master.zip && rm pydictor-master.zip
CMD /ttyd -p 80 -W bash
