"""
Quick test script to verify the API endpoints are working correctly.
"""

import requests
import time
import json

def test_api_endpoints():
    """Test all API endpoints."""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing API Endpoints")
    print("=" * 40)
    
    # Wait a moment for server to start
    time.sleep(2)
    
    endpoints = [
        ("/api/status", "GET"),
        ("/api/debug", "GET"),
        ("/api/account", "GET"),
        ("/api/orders/open", "GET"),
        ("/api/orders/history", "GET"),
        ("/api/symbols", "GET")
    ]
    
    for endpoint, method in endpoints:
        try:
            url = base_url + endpoint
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {endpoint}: OK")
                if endpoint == "/api/orders/open":
                    print(f"   Open orders: {len(data)} found")
                elif endpoint == "/api/orders/history":
                    print(f"   Order history: {len(data)} found")
                elif endpoint == "/api/debug":
                    print(f"   Bot connected: {data.get('bot_connected', False)}")
                    print(f"   Orders count: {data.get('orders_count', 0)}")
            else:
                print(f"❌ {endpoint}: HTTP {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ {endpoint}: {e}")
    
    print("\n🎉 API Test Complete!")
    print("If all endpoints show ✅, the loading issues should be fixed!")

if __name__ == "__main__":
    test_api_endpoints()
