"""
Test client for the MCP Weather Server POC
This demonstrates how to use the weather tools
"""

import requests
import json
import time

# Note: This is a sample test client.
# In production, use an actual MCP client library

def test_weather_poc():
    """
    Test the weather POC server
    Note: This assumes the server is running with an HTTP endpoint
    """
    
    print("=" * 60)
    print("MCP Weather Server - Test Client")
    print("=" * 60)
    
    # Example 1: Direct API calls (if you want to test the logic directly)
    print("\n[Example 1] Testing get_weather_by_location with London")
    print("-" * 60)
    
    # These would be the actual tool invocations in MCP
    test_locations = ["London", "Tokyo", "New York", "Sydney", "Paris"]
    
    print("Tool: get_weather_by_location")
    for location in test_locations:
        print(f"\nLocation: {location}")
        print("Status: Would call MCP server with location parameter")
    
    # Example 2: Coordinates-based weather
    print("\n\n[Example 2] Testing get_weather with coordinates")
    print("-" * 60)
    
    coords = [
        ("London", 51.5074, -0.1278),
        ("Tokyo", 35.6762, 139.6503),
        ("Sydney", -33.8688, 151.2093),
    ]
    
    for location, lat, lon in coords:
        print(f"\nLocation: {location}")
        print(f"Coordinates: ({lat}, {lon})")
        print("Status: Would call MCP server with latitude/longitude")
    
    # Example 3: Hello tool
    print("\n\n[Example 3] Testing hello tool")
    print("-" * 60)
    
    names = ["World", "MCP User", "Developer"]
    for name in names:
        print(f"Tool: hello('{name}')")
        print("Expected response: Hello {name}!")
    
    print("\n" + "=" * 60)
    print("To actually test the MCP server:")
    print("1. Start the server: python server.py")
    print("2. Use an MCP client to call the tools")
    print("3. Or connect via an application that supports MCP")
    print("=" * 60)

if __name__ == "__main__":
    test_weather_poc()
