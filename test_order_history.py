"""
Test script to verify order history API is working correctly.
"""

import requests
import time
import json

def test_order_history():
    """Test the order history API endpoint."""
    print("🧪 Testing Order History API")
    print("=" * 40)
    
    # Start the server in background
    import subprocess
    import sys
    
    print("Starting web server...")
    server_process = subprocess.Popen([sys.executable, "app.py"], 
                                    stdout=subprocess.PIPE, 
                                    stderr=subprocess.PIPE)
    
    # Wait for server to start
    time.sleep(3)
    
    try:
        # Test order history endpoint
        print("Testing /api/orders/history...")
        response = requests.get("http://localhost:5000/api/orders/history", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Order history API working!")
            print(f"   Status: {response.status_code}")
            print(f"   Orders returned: {len(data)}")
            
            if data:
                print("   Sample order:")
                print(f"   - ID: {data[0].get('orderId')}")
                print(f"   - Symbol: {data[0].get('symbol')}")
                print(f"   - Side: {data[0].get('side')}")
                print(f"   - Status: {data[0].get('status')}")
            else:
                print("   No orders found (this might be the issue)")
        else:
            print(f"❌ Order history API failed!")
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.text}")
        
        # Test debug endpoint
        print("\nTesting /api/debug...")
        debug_response = requests.get("http://localhost:5000/api/debug", timeout=5)
        if debug_response.status_code == 200:
            debug_data = debug_response.json()
            print(f"✅ Debug API working!")
            print(f"   Bot connected: {debug_data.get('bot_connected')}")
            print(f"   Orders count: {debug_data.get('orders_count')}")
            print(f"   Bot type: {debug_data.get('bot_type')}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        # Stop the server
        server_process.terminate()
        server_process.wait()
        print("\nServer stopped.")

if __name__ == "__main__":
    test_order_history()
