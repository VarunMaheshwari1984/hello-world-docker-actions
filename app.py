#!/usr/bin/env python3
"""
Simple Hello World Python application for GitHub Actions demo
"""

import datetime
import os

def main():
    """Main function that prints hello world with timestamp"""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    app_version = os.getenv("APP_VERSION", "1.0.0")
    
    print("=" * 50)
    print("🐍 Hello World from Python!VARUN ")
    print(f"⏰ Current time: {current_time}")
    print(f"📦 App version: {app_version}")
    print(f"🖥️  Running on: {os.getenv('HOSTNAME', 'local machine')}")
    print("=" * 50)
    
    # Simple calculation to show the app is working
    numbers = [1, 2, 3, 4, 5]
    result = sum(numbers)
    print(f"🧮 Sum of {numbers} = {result}")
    
    print("✅ Application completed successfully! VARUN")

if __name__ == "__main__":
    main()