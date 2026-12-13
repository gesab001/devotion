from http.server import BaseHTTPRequestHandler, HTTPServer
from RangeHTTPServer import RangeRequestHandler
import argparse
import json
from urllib.parse import parse_qs, urlparse
import os
import sys
import html

class RequestHandler(RangeRequestHandler):
    # Handle GET requests
    def do_GET(self):
        print(f"Received GET request on path: {self.path}")
        print(self)
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"GET request received!")

    # Handle POST requests
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length).decode("utf-8")
        print(f"Received POST data: {post_data}")
        # Parse URL-encoded parameters into a dictionary
        parsed_data = parse_qs(post_data)

        # Safely retrieve and sanitize values to prevent XSS
        username = html.escape(parsed_data.get("username", ["Guest"])[0])
        message = html.escape(parsed_data.get("message", ["No message provided"])[0])    
        print("username: " + username)
        print("message: " + message)
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"POST request received!")

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), RequestHandler)
    print("Server running at http://localhost:8000")
    server.serve_forever()