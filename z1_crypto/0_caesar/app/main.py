import os, random
from flask import Flask, render_template
import caesar

app = Flask(__name__)
with open('/flag', 'r') as f:
    flag = f.read()
step = random.randint(2,10)
cyphertext = caesar.caesar_encrypt(flag, step)

@app.route('/')
def home():
    return render_template('index.html', cyphertext = cyphertext)

if __name__ == '__main__':
    app.run(debug = False, host = '0.0.0.0', port = 80)
