import os
import http.server
import socketserver
from pathlib import Path

PORT = int(os.environ.get('PORT', 8766))
SERVE_DIR = Path(__file__).parent

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SERVE_DIR), **kwargs)

    def do_GET(self):
        if self.path == '/' or self.path == '':
            self.path = '/cut_program.html'
        super().do_GET()

    def log_message(self, format, *args):
        print(f"[{self.address_string()}] {format % args}")

with socketserver.TCPServer(('0.0.0.0', PORT), Handler) as httpd:
    print(f"Cut Program server running on port {PORT}")
    httpd.serve_forever()
