"""
Traffic simulation script for FastAPI observability demo
Generates HTTP requests to create metrics, logs, and traces
"""

import requests
import time
import random
from datetime import datetime

# FastAPI service URL
BASE_URL = "http://localhost:8000"

def simulate_traffic():
    """
    Generate realistic traffic patterns to the FastAPI service
    This will create data for all three observability pillars:
    - Metrics: Request counts, response times, status codes
    - Logs: Structured JSON logs from each request
    - Traces: Distributed tracing spans for each request
    """
    
    endpoints = [
        "/ping",    # Main endpoint (80% of traffic)
        "/",        # Root endpoint (15% of traffic)  
        "/docs",    # API docs (5% of traffic)
    ]
    
    # Weight endpoints by expected traffic distribution
    endpoint_weights = [0.8, 0.15, 0.05]
    
    print(f"🚀 Starting traffic simulation against {BASE_URL}")
    print("This will generate requests every 1-3 seconds...")
    print("Press Ctrl+C to stop\n")
    
    request_count = 0
    
    try:
        while True:
            # Choose endpoint based on weights
            endpoint = random.choices(endpoints, weights=endpoint_weights)[0]
            url = BASE_URL + endpoint
            
            try:
                # Make the request
                start_time = time.time()
                response = requests.get(url, timeout=5)
                response_time = (time.time() - start_time) * 1000  # ms
                
                request_count += 1
                
                # Log the request details
                print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                      f"Request #{request_count:3d} | "
                      f"{endpoint:10s} | "
                      f"Status: {response.status_code} | "
                      f"Time: {response_time:6.1f}ms")
                
            except requests.exceptions.RequestException as e:
                print(f"❌ Request failed: {e}")
            
            # Random delay between requests (1-3 seconds)
            time.sleep(random.uniform(1, 3))
            
    except KeyboardInterrupt:
        print(f"\n✅ Traffic simulation stopped after {request_count} requests")

if __name__ == "__main__":
    simulate_traffic()
