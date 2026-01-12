"""
Web Counter Application - DISK-BASED VERSION (Part 2)
Counter stored on filesystem instead of RAM
Uses Waitress for Windows compatibility and high performance
"""
from flask import Flask, jsonify
import threading
import os

app = Flask(__name__)

# File path for counter storage
COUNTER_FILE = 'counter_data.txt'
counter_lock = threading.Lock()


def read_counter():
    """Read counter value from disk"""
    try:
        if os.path.exists(COUNTER_FILE):
            with open(COUNTER_FILE, 'r') as f:
                return int(f.read().strip())
        else:
            return 0
    except (ValueError, IOError):
        return 0


def write_counter(value):
    """Write counter value to disk"""
    with open(COUNTER_FILE, 'w') as f:
        f.write(str(value))


def increment_counter():
    """Thread-safe increment operation"""
    with counter_lock:
        current = read_counter()
        current += 1
        write_counter(current)
        return current


def get_counter():
    """Thread-safe read operation"""
    with counter_lock:
        return read_counter()


def reset_counter():
    """Thread-safe reset operation"""
    with counter_lock:
        write_counter(0)


@app.route('/')
def home():
    """Home page to verify server is running"""
    current_count = get_counter()
    return jsonify({
        'status': 'running',
        'message': 'Web Counter Application (DISK-BASED) is running!',
        'storage': 'filesystem',
        'current_count': current_count,
        'endpoints': {
            '/inc': 'Increment counter (GET/POST)',
            '/count': 'Get current count (GET)',
            '/reset': 'Reset counter to 0 (POST)'
        }
    })


@app.route('/inc', methods=['GET', 'POST'])
def increment():
    """Increment the counter by 1"""
    increment_counter()
    return '', 204  # No content response for faster processing


@app.route('/count', methods=['GET'])
def get_count():
    """Get the current counter value"""
    current_count = get_counter()
    return jsonify({'count': current_count})


@app.route('/reset', methods=['POST'])
def reset():
    """Reset the counter to 0"""
    reset_counter()
    return '', 204


if __name__ == '__main__':
    print("=" * 60)
    print("Starting Web Counter Application (DISK-BASED)")
    print("=" * 60)
    print("Storage: Filesystem (counter_data.txt)")
    print("URL: http://127.0.0.1:8081")
    print("=" * 60)
    
    # Initialize counter file
    if not os.path.exists(COUNTER_FILE):
        write_counter(0)
    
    try:
        from waitress import serve
        print("Server: Waitress (Production WSGI Server)")
        print("Threads: 100")
        print("\nServer is ready to accept connections!")
        print("Test: Open http://127.0.0.1:8081 in your browser")
        print("Press Ctrl+C to stop\n")
        
        # Serve with waitress on port 8081 to avoid conflict
        serve(
            app,
            host='0.0.0.0',
            port=8081,
            threads=100,
            channel_timeout=30
        )
    except ImportError:
        print("Server: Flask (Development - Install waitress for better performance)")
        print("\nServer is ready to accept connections!")
        print("Test: Open http://127.0.0.1:8081 in your browser")
        print("Press Ctrl+C to stop\n")
        app.run(host='0.0.0.0', port=8081, threaded=True, debug=False)
    except KeyboardInterrupt:
        print("\n\nServer stopped by user")
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
