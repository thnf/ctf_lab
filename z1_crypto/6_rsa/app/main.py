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
(plaintext, ciphertext1, ciphertext2, n, e_2048, e) = rsa.encrypt()

@app.route('/')
def home():
    return render_template('index.html', ciphertext1 = ciphertext1, ciphertext2 = ciphertext2, n = n, e_2048 = e_2048, e = e)

@app.route('/check')
def check():
    userPlaintext = request.args.get('plaintext')
    if str(userPlaintext) == str(plaintext):
        return flag
    else:
        return 'Wrong!'

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
