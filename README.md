# Web Counter Application

A multithreaded web counter application with performance testing for concurrent clients - for counter in RAM and on the Disk.

## Task Scenarios

1. **Scenario 1:** One client makes 10K requests sequentially → count = 10K
2. **Scenario 2:** Two clients make 10K requests each → count = 20K
3. **Scenario 3:** Five clients make 10K requests each → count = 50K
4. **Scenario 4:** Ten clients make 10K requests each → count = 100K

## Features

- **Thread-safe counter** stored in RAM using `threading.Lock()`
- **Production WSGI server** (Waitress) for high-performance testing
- **Connection pooling** with HTTP keep-alive for optimal speed
- **Performance testing** with 1, 2, 5, and 10 concurrent clients

**Note:** Uses `127.0.0.1` instead of `localhost` for optimal speed on Windows.

## Quick Start - Part 01 (counter in the RAM)

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start Server (Terminal 1)

```bash
python server.py
```

**Expected output:**
```
============================================================
Starting Web Counter Application
============================================================
Server: Waitress (Production WSGI Server)
URL: http://127.0.0.1:8080
Threads: 100 (high concurrency support)
============================================================

Server is ready to accept connections...
```

**Keep this terminal running!**

### 3. Run Tests (Terminal 2)

```bash
python test_scenarios.py
```

Results are saved to: `task01_part01_results.txt`

## Requirements

- Python 3.8+
- Flask 3.0.0
- requests 2.31.0
- waitress 3.0.0


## Quick Start - Part 02 (counter on the Disk)

### 1. Start Server (Terminal 1)

```bash
python server_2.py
```

### 2. Run Tests (Terminal 2)

```bash
python test_scenarios_2.py
```

Results are saved to: `_task01_part02_results.txt`

## Summary

Final summary for both tests are available in the `_summary.md` file.
