"""
Production Server for Web Counter Application - DISK-BASED VERSION
Uses Waitress WSGI server (Windows-compatible, production-ready)
Counter stored on filesystem instead of RAM
"""
import sys
import os
from waitress import serve
from app_2 import app, COUNTER_FILE, write_counter

def main():
    try:
        print("="*60)
        print("Starting Web Counter Application (DISK-BASED)")
        print("="*60)
        print("Storage: Filesystem (counter_data.txt)")
        print("Server: Waitress (Production WSGI Server)")
        print("URL: http://127.0.0.1:8081")
        print("Threads: 100 (high concurrency support)")
        print("="*60)
        
        # Initialize counter file
        if not os.path.exists(COUNTER_FILE):
            write_counter(0)
            print("Initialized counter file: counter_data.txt")
        else:
            print(f"Using existing counter file: {COUNTER_FILE}")
        
        print("\nServer is ready to accept connections...")
        print("Test it: Open http://127.0.0.1:8081 in your browser")
        print("Press Ctrl+C to stop the server\n")
        
        # Serve with waitress - production-ready WSGI server
        # Works great on Windows with high concurrency
        serve(
            app,
            host='0.0.0.0',
            port=8081,  # Different port to avoid conflict with RAM version
            threads=100,  # Support up to 100 concurrent requests
            channel_timeout=30,
            connection_limit=1000,
            cleanup_interval=10,
            expose_tracebacks=False
        )
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nERROR: Server failed to start!")
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
