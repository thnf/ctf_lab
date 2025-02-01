# args是http GET请求的参数
# 返回True表示判题成功
# 判题失败时，直接返回错误提示字符串即可
import requests
import os
def judge(args: dict):
    ret = requests.get('http://localhost/test.php')
    if ret.text.strip() == os.getenv('RANDOM_OUTPUT'):
        return True
    return '结果不正确'
