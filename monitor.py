#!/usr/bin/env python3
"""
DDoS Attack Monitor - Educational Purpose Only
This script monitors the vulnerable server during DDoS attacks.
"""

import time
import requests
import json
import sys
from datetime import datetime

class DDosMonitor:
    def __init__(self, target_url="http://vulnerable-server:8080"):
        self.target_url = target_url
        self.stats_url = f"{target_url}/stats"
        self.running = True
        self.previous_requests = 0
        
    def get_server_stats(self):
        """Fetch stats from the vulnerable server"""
        try:
            response = requests.get(self.stats_url, timeout=5)
            if response.status_code == 200:
                return response.json()
            else:
                return None
        except requests.exceptions.RequestException as e:
            return None
    
    def calculate_rps(self, current_requests):
        """Calculate requests per second"""
        if self.previous_requests == 0:
            self.previous_requests = current_requests
            return 0
        
        rps = current_requests - self.previous_requests
        self.previous_requests = current_requests
        return rps
    
    def format_uptime(self, seconds):
        """Format uptime in human readable format"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    
    def monitor(self):
        """Main monitoring loop"""
        print("🔍 DDoS Attack Monitor Starting...")
        print(f"📡 Monitoring: {self.target_url}")
        print("=" * 80)
        
        while self.running:
            try:
                stats = self.get_server_stats()
                
                if stats:
                    # Calculate metrics
                    rps = self.calculate_rps(stats['total_requests'])
                    uptime_formatted = self.format_uptime(stats['uptime_seconds'])
                    
                    # Server status
                    status = "🟢 HEALTHY" if stats['active_connections'] < 100 else "🟡 STRESSED"
                    if stats['active_connections'] > 500:
                        status = "🔴 OVERLOADED"
                    
                    # Display current stats
                    print(f"\r{datetime.now().strftime('%H:%M:%S')} | "
                          f"Status: {status} | "
                          f"Uptime: {uptime_formatted} | "
                          f"Total Requests: {stats['total_requests']:,} | "
                          f"Active Connections: {stats['active_connections']:,} | "
                          f"RPS: {rps:,}", end="", flush=True)
                    
                    # Alert conditions
                    if stats['active_connections'] > 1000:
                        print(f"\n⚠️  ALERT: Very high connection count: {stats['active_connections']}")
                    
                    if rps > 100:
                        print(f"\n🚨 ALERT: High request rate: {rps} requests/second")
                
                else:
                    print(f"\r{datetime.now().strftime('%H:%M:%S')} | "
                          f"Status: 🔴 SERVER DOWN | "
                          f"Cannot connect to target server", end="", flush=True)
                
                time.sleep(1)
                
            except KeyboardInterrupt:
                self.running = False
                break
            except Exception as e:
                print(f"\n❌ Monitor error: {e}")
                time.sleep(5)
        
        print("\n🛑 Monitor stopped.")

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="DDoS Attack Monitor - Educational Purpose Only"
    )
    parser.add_argument("--target", default="http://vulnerable-server:8080",
                       help="Target server URL (default: http://vulnerable-server:8080)")
    
    args = parser.parse_args()
    
    try:
        monitor = DDosMonitor(args.target)
        monitor.monitor()
    except KeyboardInterrupt:
        print("\n🛑 Monitor interrupted by user.")
        sys.exit(0)

if __name__ == "__main__":
    main()
