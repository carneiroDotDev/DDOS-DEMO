#!/usr/bin/env python3
"""
Vulnerable HTTP Server - Educational Purpose Only
This server is intentionally vulnerable to DDoS attacks for demonstration purposes.
It has limited connection handling and no rate limiting.
"""

import socket
import threading
import time
import sys
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
from socketserver import ThreadingMixIn
import json
import datetime
import resource
import os

class VulnerableHTTPRequestHandler(BaseHTTPRequestHandler):
    """HTTP request handler with intentional vulnerabilities"""
    
    # Class variables to track server stats
    total_requests = 0
    active_connections = 0
    start_time = time.time()
    lock = threading.Lock()
    
    def log_message(self, format, *args):
        """Override to reduce console spam during attack"""
        pass
    
    def do_GET(self):
        """Handle GET requests"""
        with self.lock:
            VulnerableHTTPRequestHandler.total_requests += 1
            VulnerableHTTPRequestHandler.active_connections += 1
        
        try:
            # VULNERABILITY: Consume lots of memory per request
            # Create large objects that aren't garbage collected quickly
            waste_memory = ['x' * 10000 for _ in range(100)]  # ~1MB per request
            
            # VULNERABILITY: Add artificial processing delay
            time.sleep(0.5)  # Hold each request for 0.5 seconds
            
            if self.path == '/':
                self.serve_homepage()
            elif self.path == '/stats':
                self.serve_stats()
            elif self.path == '/slow':
                self.serve_slow_page()
            elif self.path.startswith('/api/'):
                self.serve_api()
            else:
                self.serve_404()
                
            # VULNERABILITY: Keep reference to prevent garbage collection
            if hasattr(self.server, 'active_connections_list'):
                self.server.active_connections_list.append(waste_memory)
                
        finally:
            with self.lock:
                VulnerableHTTPRequestHandler.active_connections -= 1
    
    def serve_homepage(self):
        """Serve the main page with server info"""
        uptime = time.time() - self.start_time
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Vulnerable Demo Server</title>
            <meta http-equiv="refresh" content="2">
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background: #f0f0f0; }}
                .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; }}
                .stats {{ background: #e8f4fd; padding: 15px; border-radius: 5px; margin: 20px 0; }}
                .warning {{ background: #ffebee; padding: 15px; border-radius: 5px; margin: 20px 0; color: #c62828; }}
                .endpoint {{ background: #f5f5f5; padding: 10px; margin: 10px 0; border-left: 4px solid #2196f3; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🎯 Vulnerable Demo Server</h1>
                
                <div class="warning">
                    <strong>⚠️ WARNING:</strong> This server is intentionally vulnerable for educational purposes only!
                </div>
                
                <div class="stats">
                    <h3>📊 Server Statistics</h3>
                    <p><strong>Uptime:</strong> {uptime:.1f} seconds</p>
                    <p><strong>Total Requests:</strong> {self.total_requests}</p>
                    <p><strong>Active Connections:</strong> {self.active_connections}</p>
                    <p><strong>Current Time:</strong> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                </div>
                
                <h3>📋 Available Endpoints</h3>
                <div class="endpoint">
                    <strong>GET /</strong> - This homepage (auto-refreshes every 2 seconds)
                </div>
                <div class="endpoint">
                    <strong>GET /stats</strong> - JSON statistics
                </div>
                <div class="endpoint">
                    <strong>GET /slow</strong> - Slow response (simulates heavy processing)
                </div>
                <div class="endpoint">
                    <strong>GET /api/*</strong> - Simple API endpoints
                </div>
                
                <h3>🔧 Server Configuration</h3>
                <ul>
                    <li>No connection limits</li>
                    <li>No rate limiting</li>
                    <li>No request timeout</li>
                    <li>Vulnerable to connection exhaustion</li>
                </ul>
                
                <p><em>Page auto-refreshes every 2 seconds to show real-time stats during attack</em></p>
            </div>
        </body>
        </html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.send_header('Content-length', len(html.encode()))
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_stats(self):
        """Serve JSON statistics"""
        stats = {
            'uptime_seconds': time.time() - self.start_time,
            'total_requests': self.total_requests,
            'active_connections': self.active_connections,
            'timestamp': datetime.datetime.now().isoformat(),
            'server_info': {
                'vulnerable': True,
                'rate_limiting': False,
                'connection_limits': False
            }
        }
        
        response = json.dumps(stats, indent=2)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Content-length', len(response.encode()))
        self.end_headers()
        self.wfile.write(response.encode())
    
    def serve_slow_page(self):
        """Serve a slow response to simulate heavy processing"""
        # Intentional delay to make server more vulnerable
        time.sleep(2)
        
        html = """
        <html>
        <body>
            <h1>Slow Response</h1>
            <p>This page took 2 seconds to load, simulating heavy server processing.</p>
            <p>During a DDoS attack, these slow responses will quickly exhaust server resources.</p>
        </body>
        </html>
        """
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.send_header('Content-length', len(html.encode()))
        self.end_headers()
        self.wfile.write(html.encode())
    
    def serve_api(self):
        """Serve simple API responses"""
        api_response = {
            'message': 'API endpoint responding',
            'path': self.path,
            'timestamp': datetime.datetime.now().isoformat(),
            'request_count': self.total_requests
        }
        
        response = json.dumps(api_response)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Content-length', len(response.encode()))
        self.end_headers()
        self.wfile.write(response.encode())
    
    def serve_404(self):
        """Serve 404 response"""
        html = """
        <html>
        <body>
            <h1>404 - Page Not Found</h1>
            <p>The requested page was not found on this server.</p>
        </body>
        </html>
        """
        
        self.send_response(404)
        self.send_header('Content-type', 'text/html')
        self.send_header('Content-length', len(html.encode()))
        self.end_headers()
        self.wfile.write(html.encode())

class VulnerableHTTPServer(ThreadingMixIn, HTTPServer):
    """HTTP Server with threading but no connection limits (vulnerable)"""
    
    def __init__(self, server_address, RequestHandlerClass):
        super().__init__(server_address, RequestHandlerClass)
        # Intentionally vulnerable settings
        self.allow_reuse_address = True
        
        # EXTREME VULNERABILITY: Very low limits to crash quickly
        self.request_queue_size = 5  # Very small queue (default is usually 5-50)
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Memory exhaustion: Store all connections in memory
        self.active_connections_list = []
        
        # No max connections limit - this is the vulnerability!
        # In a real server, you'd set something like:
        # self.max_connections = 100

def main():
    parser = argparse.ArgumentParser(
        description="Vulnerable HTTP Server - Educational Purpose Only",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
This server is intentionally vulnerable to DDoS attacks for demonstration purposes.
It has no connection limits, no rate limiting, and slow endpoints.

Examples:
  python vulnerable_server.py --port 8080
  python vulnerable_server.py --host 0.0.0.0 --port 80
        """
    )
    
    parser.add_argument("--host", default="0.0.0.0",
                       help="Host to bind to (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8080,
                       help="Port to bind to (default: 8080)")
    
    args = parser.parse_args()
    
    # Validate port
    if args.port <= 0 or args.port > 65535:
        print("Error: Port must be between 1 and 65535")
        sys.exit(1)
    
    try:
        # Create and start the vulnerable server
        server = VulnerableHTTPServer((args.host, args.port), VulnerableHTTPRequestHandler)
        
        print(f"🎯 Starting Vulnerable Demo Server")
        print(f"📡 Listening on http://{args.host}:{args.port}")
        print(f"⚠️  This server is intentionally vulnerable for educational purposes!")
        print(f"🌐 Open http://localhost:{args.port} in your browser")
        print(f"📊 View stats at http://localhost:{args.port}/stats")
        print(f"🐌 Try slow endpoint at http://localhost:{args.port}/slow")
        print(f"🔌 Press Ctrl+C to stop the server\n")
        
        # Start serving
        server.serve_forever()
        
    except KeyboardInterrupt:
        print("\n[!] Shutting down server...")
        server.shutdown()
        print("[+] Server stopped.")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"Error: Port {args.port} is already in use. Try a different port.")
        else:
            print(f"Error starting server: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
