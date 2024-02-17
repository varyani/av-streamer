#!/usr/bin/env python3
from http.server import HTTPServer, SimpleHTTPRequestHandler
import sys
import time

class CORSRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        return super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def log_message(self, format, *args):
        # Get the current timestamp in microseconds
        timestamp_microseconds = int(time.time() * 1_000_000)
        # Print the timestamp along with the log message
        print(f"[{timestamp_microseconds} μs] {format % args}")

host = sys.argv[1] if len(sys.argv) > 1 else '0.0.0.0'
port = int(sys.argv[2]) if len(sys.argv) > 2 else 8080

print(f"Listening on {host}:{port}")
httpd = HTTPServer((host, port), CORSRequestHandler)
httpd.serve_forever()
