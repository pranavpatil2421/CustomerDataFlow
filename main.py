import subprocess
import sys
import time
import requests
import os

# This file manages intial endpoints postings.
# Ensure repo root is in sys.path so backend is importable.
repo_root = os.path.dirname(__file__)
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)

import backend.app as backend_app

url = f"http://{backend_app.HOST}:{backend_app.PORT}/products"

# Start server
p = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.app:app", "--host", str(backend_app.HOST), "--port", str(backend_app.PORT)])
time.sleep(2)  # Wait for server to start

try:
    # Post test product
    r = requests.post(url, json={"name":"test-item","price":99.99,"qty":1})
    print('POST', r.status_code, r.json())
    
    # Get products
    r2 = requests.get(url)
    print('GET', r2.status_code, r2.json())
finally:
    p.terminate()

