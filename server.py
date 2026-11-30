"""
Mini-Courier Planner - Local Browser Web Server
Design & Analysis of Algorithms (ETCCDA302)
K.R. Mangalam University
Author: Shivam Kumar Roy | Faculty: Dr. Shweta Agarwal
"""

import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Enable CORS and disable cache for smooth interactive development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()


def start_server():
    os.chdir(DIRECTORY)
    url = f"http://localhost:{PORT}/web_dashboard.html"

    print("=" * 75)
    print("   K.R. MANGALAM UNIVERSITY - DESIGN & ANALYSIS OF ALGORITHMS (ETCCDA302)")
    print("           MINI-COURIER PLANNER - INTERACTIVE BROWSER DASHBOARD")
    print("         Student: Shivam Kumar Roy | Faculty: Dr. Shweta Agarwal")
    print("=" * 75)
    print(f"\n[+] Local Server started at: {url}")
    print("[+] Opening your default web browser automatically...")
    print("[+] Press Ctrl+C in this terminal window to stop the server.\n")

    # Automatically open default browser
    try:
        webbrowser.open(url)
    except Exception as e:
        print(f"[-] Could not auto-open browser: {e}. Please manually open {url}")

    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[!] Server stopped cleanly. Goodbye!")
            httpd.server_close()


if __name__ == "__main__":
    start_server()
