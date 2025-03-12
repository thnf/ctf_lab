import os
from flask import Flask, render_template
import rsa
from flask import request

app = Flask(__name__)
plaintext = rsa.genPlainText()
cyphertext = rsa.rsaEncrypt(plaintext)

@app.route('/')
def home():
    return render_template('index.html', cyphertext = cyphertext)

@app.route('/check')
def check():
    userPlaintext = request.args.get('plaintext')
    if str(userPlaintext) == str(plaintext):
        with open('/flag', 'r') as f:
            flag = f.read()
        return flag
    else:
        return 'Wrong!'

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
