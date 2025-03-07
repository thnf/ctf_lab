import os
from flask import Flask, render_template
import caesar_variation
from flask import request

app = Flask(__name__)
plaintext = caesar_variation.genRandomFlag()
cyphertext = caesar_variation.caesarVariation(plaintext)

@app.route('/')
def home():
    return render_template('index.html', cyphertext = cyphertext, firstChar = plaintext[0])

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
    app.run(debug = True, host = '0.0.0.0', port = 80)
