import os

from flask import Flask, render_template, request, session
from getPIN2 import get_pin

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route('/')
def index():
    pin = get_pin()
    return render_template('index.html', pin=pin)

@app.route('/readme')
def readme():
    with open('readme.txt', 'r') as f:
        readme = f.read()
    readme = readme.replace('\n', '<br>')
    return readme


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
    # print(get_pin())
