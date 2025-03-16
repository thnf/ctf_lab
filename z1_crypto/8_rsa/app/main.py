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
plaintext, p, q, A, B, fake_e, txn_dp, txn_dq, C = rsa.encrypt()

@app.route('/')
def home():
    return render_template('index.html', p = p, q = q, A = A, B = B,
                                         fake_e = fake_e,
                                         txn_dp = txn_dp,
                                         txn_dq = txn_dq,
                                         C = C)

@app.route('/check')
def check():
    userPlaintext = request.args.get('plaintext')
    if str(userPlaintext) == str(plaintext):
        return flag
    else:
        return 'Wrong!'

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
