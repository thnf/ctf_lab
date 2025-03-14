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
(p, q, n, phi, e, ciphertext) = rsa.generate_problem(flag)

@app.route('/')
def home():
    return render_template('index.html', ciphertext = str(ciphertext), e = e, phi = phi, n = n)

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
