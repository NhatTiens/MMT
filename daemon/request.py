#
# Copyright (C) 2025 pdnguyen of HCMC University of Technology VNU-HCM.
# All rights reserved.
# This file is part of the CO3093/CO3094 course.
#

"""
daemon.request
~~~~~~~~~~~~~~~~~

Simplified Request class — used to parse basic HTTP GET requests
for serving index.html and login.html pages.
"""
from .dictionary import CaseInsensitiveDict
class Request:
    """Simplified Request parser for testing HTML serving."""

    def __init__(self):
        self.method = None
        self.path = None
        self.version = None
        self.headers = {}
        self.routes = {}
        self.hook = None
        self.body = None

    def extract_request_line(self, request):
        """Extract method, path, version from request line."""
        try:
            lines = request.splitlines()
            first_line = lines[0]
            method, path, version = first_line.split()

            # Nếu người dùng chỉ gõ '/', map thành index.html
            if path == '/':
                path = '/index.html'
            elif path == '/login':
                path = '/login.html'

            return method, path, version
        except Exception as e:
            print("[Request] Failed to parse request line:", e)
            return None, None, None

    def prepare_headers(self, request):
        """Extract headers dictionary from HTTP request."""
        headers = {}
        for line in request.split('\r\n')[1:]:
            if ': ' in line:
                key, val = line.split(': ', 1)
                headers[key.lower()] = val
        return headers

    def prepare(self, request, routes=None):
        """Prepare Request fields from raw HTTP message."""
        self.method, self.path, self.version = self.extract_request_line(request)
        print("[Request] {} path {} version {}".format(self.method, self.path, self.version))

        # 1️⃣ Split header and body
        if "\r\n\r\n" in request:
            header_part, body_part = request.split("\r\n\r\n", 1)
        else:
            header_part, body_part = request, ""

        # 2️⃣ Parse header
        self.headers = self.prepare_headers(header_part)

        # 3️⃣ Parse POST body (form-data or JSON)
        if self.method == "POST" and body_part:
            import json, urllib.parse
            try:
                self.body = body_part
            except json.JSONDecodeError:
                self.body = dict(urllib.parse.parse_qsl(body_part))
        else:
            self.body = {}

        # 4️⃣ Attach route
        if routes:
            self.routes = routes
            self.hook = routes.get((self.method, self.path))

        return


