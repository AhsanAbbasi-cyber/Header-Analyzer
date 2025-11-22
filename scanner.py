#!/usr/bin/env python3
import requests

def scan_headers(url):
    try:
        response = requests.get(url, timeout=5)
    except Exception as e:
        print(f"[!] Error accessing URL: {e}")
        return
    
    print(f"\n🔍 Scanning Security Headers for: {url}\n")
    
    required = [
        "Content-Security-Policy",
        "X-Frame-Options",
        "Strict-Transport-Security",
        "X-Content-Type-Options",
        "Referrer-Policy",
        "Permissions-Policy"
    ]
    
    for header in required:
        if header in response.headers:
            print(f"[✓] {header:30} - Present")
        else:
            print(f"[x] {header:30} - MISSING ❗ | Possible Risk")
    
    print("\n🔹 Scan Completed.")

if __name__ == "__main__":
    url = input("Enter Website URL (with http/https): ")
    scan_headers(url)
