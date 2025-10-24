#!/usr/bin/env python3
"""
Learning Test - Let's understand each concept
"""

import requests
import os

print("=== LEARNING TEST ===")

# Test 1: Basic request
print("\n1. Testing basic web request...")
try:
    response = requests.get('https://httpbin.org/json', timeout=5)
    print(f"Status Code: {response.status_code}")
    print(f"Headers: {dict(response.headers)}")
    print("✅ Request successful!")
except Exception as e:
    print(f"❌ Request failed: {e}")

# Test 2: Directory creation
print("\n2. Testing directory creation...")
os.makedirs("test_directory", exist_ok=True)
print("✅ Directory created!")

# Test 3: File operations
print("\n3. Testing file operations...")
with open("test_directory/test.txt", "w") as f:
    f.write("Hello Ubuntu!")
print("✅ File written!")

print("\n🎉 All basic tests completed!")
