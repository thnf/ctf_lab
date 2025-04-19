# 原题中的getPIN.py获取的PIN码与flask运行日志文件python.log中的PIN码不同
# 估计是不同flask版本的PIN码生成方式不同
# 改成获取flask运行日志文件python.log中的PIN码
# 示例输出: Debugger PIN: 386-004-105

def get_pin():
    with open('python.log', 'r') as f:
        for line in f:
            if 'Debugger PIN' in line:
                return line.split(':')[1].strip()