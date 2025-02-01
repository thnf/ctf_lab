# args是http GET请求的参数
# 返回True表示判题成功
# 判题失败时，直接返回错误提示字符串即可
import requests
import os

def test(argName: str, randomValue: str):
    params = {}
    params[argName] = randomValue
    ret = requests.get('http://localhost/test.php', params = params)
    return ret.text.strip() == randomValue

def judge(args: dict):
    argName = os.getenv('RANDOM_ARG_NAME')
    randomValue = '8877734kj'
    testCases = [
        'ksjdf834jsdklfj',
        'kfweoirjksjdf834jsdklfj',
        'kfw234234eoirjksjdf834jsdklfj',
    ]
    for randomValue in testCases:
        if not test(argName, randomValue):
            return '结果不正确'
    return True
