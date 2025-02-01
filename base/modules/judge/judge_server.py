import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

flag = input()

sys.path.append('/')

class Handler(BaseHTTPRequestHandler):
    def getArgs(self):
        try:
            query = urllib.parse.urlparse(self.path).query
            return dict(urllib.parse.parse_qsl(query))
        except:
            return {}

    def judge(self):
        import judge
        try:
            result = judge.judge(self.getArgs())
        except:
            import traceback
            return traceback.format_exc()
        if result == True:
            return flag
        return result

    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(self.judge().encode('utf-8'))

if __name__ == '__main__':
    server = HTTPServer(('localhost', 5000), Handler)
    server.serve_forever()
