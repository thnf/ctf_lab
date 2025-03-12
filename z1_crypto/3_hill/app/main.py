import os
from flask import Flask, render_template
import hill
from flask import request

app = Flask(__name__)

matrix = hill.genInvertibleMatrix()
plaintext = hill.genPlainText()
ciphertext = hill.hillEncrypt(plaintext, matrix)

@app.route('/')
def home():
    return render_template('index.html', ciphertext = ciphertext, matrix = matrix)

@app.route('/check')
def check():
    userPlaintext = request.args.get('plaintext')
    if userPlaintext == plaintext:
        with open('/flag', 'r') as f:
            flag = f.read()
        return flag
    else:
        return 'Wrong!'

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
