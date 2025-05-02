from flask import Flask, request

app = Flask(__name__)

functions=globals()['__builtins__'].__dict__


@app.route('/', methods=['GET'])
def index():
    return open(__file__).read()

@app.route('/hack',methods=['POST'])
def hack():
    stack = []
    stack.append('print')
    something=request.get_json().get("something")
    if not something:
        return "no"
    stack.extend(something)
    args=stack.pop()
    func=stack.pop()
    functions[func](args)
    return "yes"

if __name__ == '__main__':
    app.run()