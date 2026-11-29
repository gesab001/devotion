#!C:\Python312\python.exe
import os
import sys
import html
from urllib.parse import parse_qs

# 1. Read HTTP request metadata from environment variables
request_method = os.environ.get("REQUEST_METHOD", "GET")
user_agent = os.environ.get("HTTP_USER_AGENT", "Unknown")
client_ip = os.environ.get("REMOTE_ADDR", "Unknown")

# 2. Extract request data (handles both GET query strings and POST bodies)
raw_data = ""
if request_method == "POST":
    try:
        content_length = int(os.environ.get("CONTENT_LENGTH", 0))
        raw_data = sys.stdin.read(content_length)
    except ValueError:
        raw_data = ""
elif request_method == "GET":
    raw_data = os.environ.get("QUERY_STRING", "")

# Parse URL-encoded parameters into a dictionary
parsed_data = parse_qs(raw_data)

# Safely retrieve and sanitize values to prevent XSS
username = html.escape(parsed_data.get("username", ["Guest"])[0])
message = html.escape(parsed_data.get("message", ["No message provided"])[0])

# 3. Output HTTP Headers (MUST end with a blank line)
print("Content-Type: text/html; charset=utf-8")
print()  # Blank line separating headers from body

# 4. Output HTML Response Body
print(f"""<!DOCTYPE html>
<html>
<head><title>CGI Response</title></head>
<body>
    <h1>HTTP Request Processed</h1>
    <ul>
        <li><strong>HTTP Method:</strong> {request_method}</li>
        <li><strong>Client IP:</strong> {client_ip}</li>
        <li><strong>User-Agent:</strong> {html.escape(user_agent)}</li>
        <li><strong>Received Name:</strong> {username}</li>
        <li><strong>Received Message:</strong> {message}</li>
    </ul>
    <a href="/index.html">Go Back</a>
</body>
</html>
""")