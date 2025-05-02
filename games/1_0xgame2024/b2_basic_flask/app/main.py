from flask import Flask, request
import json

app = Flask(__name__)

'''
'''
def merge(src, magic):
    for k, v in src.items():
        if hasattr(magic, '__getitem__'):
            if magic.get(k) and type(v) == dict:
                merge(v, magic.get(k))
            else:
                magic[k] = v
        elif hasattr(magic, k) and type(v) == dict:
            merge(v, getattr(magic, k))
        else:
            setattr(magic, k, v)


class Magic():
    def __init__(self):
        pass


magic = Magic()


@app.route('/',methods=['GET','POST'])
def index():
    if request.method=='GET':
        return open("main.py").read()
    merge(request.get_json(), magic)
    return "good"


if __name__ == '__main__':
    app.run()
