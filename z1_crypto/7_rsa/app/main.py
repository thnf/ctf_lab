import os
from flask import Flask, render_template
import rsa
from flask import request

def read_flag():
    with open('/flag', 'r') as f:
        flag = f.read()
    return flag

app = Flask(__name__)
flag = read_flag()
(plaintext, n1, n2, n3, c1, c2, c3, time1, time2, time3) = rsa.encrypt()

@app.route('/')
def home():
    return render_template('index.html', n1 = n1, n2 = n2, n3 = n3,
                                         c1 = c1, c2 = c2, c3 = c3,
                                         time1 = time1,
                                         time2 = time2,
                                         time3 = time3)

@app.route('/check')
def check():
    userPlaintext = request.args.get('plaintext')
    if str(userPlaintext) == str(plaintext):
        return flag
    else:
        return 'Wrong!'

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
