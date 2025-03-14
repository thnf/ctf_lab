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
bit_size = 20
public_key, private_key = rsa.generate_keypair(bit_size)
ciphertext = rsa.encrypt(flag, public_key)

@app.route('/')
def home():
    return render_template('index.html', ciphertext = str(ciphertext), n = public_key[0], e = public_key[1])

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
