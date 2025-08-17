#!/usr/bin/env python3
"""
Password Hasher Web Application Startup Script
This script sets up a virtual environment and starts the Flask app.
"""

import os
import sys
import subprocess
import platform

def run_command(command, check=True):
    """Run a shell command and return the result."""
    try:
        result = subprocess.run(command, shell=True, check=check, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr

def get_ip_address():
    """Get the local IP address for network access."""
    if platform.system() == "Darwin":  # macOS
        success, stdout, stderr = run_command("ifconfig | grep 'inet ' | grep -v 127.0.0.1 | awk '{print $2}' | head -n 1", check=False)
        if success and stdout.strip():
            return stdout.strip()
    elif platform.system() == "Linux":
        success, stdout, stderr = run_command("hostname -I | awk '{print $1}'", check=False)
        if success and stdout.strip():
            return stdout.strip()
    elif platform.system() == "Windows":
        success, stdout, stderr = run_command("ipconfig | findstr IPv4", check=False)
        if success and stdout.strip():
            # Extract IP from Windows ipconfig output
            lines = stdout.strip().split('\n')
            for line in lines:
                if '192.168.' in line or '10.' in line:
                    ip = line.split(':')[-1].strip()
                    return ip
    return None

def main():
    print("🔐 Starting Password Hasher Web Application...")
    print()
    
    # Check if Python is available
    if not run_command("python3 --version", check=False)[0]:
        print("❌ Python 3 is not available. Please install Python 3 first.")
        return
    
    # Create virtual environment if it doesn't exist
    if not os.path.exists("venv"):
        print("📦 Creating virtual environment...")
        success, stdout, stderr = run_command("python3 -m venv venv")
        if success:
            print("✅ Virtual environment created!")
        else:
            print("❌ Failed to create virtual environment:")
            print(stderr)
            return
    else:
        print("✅ Virtual environment already exists")
    
    # Determine the correct Python executable
    if platform.system() == "Windows":
        python_exe = "venv\\Scripts\\python.exe"
        pip_exe = "venv\\Scripts\\pip.exe"
    else:
        python_exe = "venv/bin/python"
        pip_exe = "venv/bin/pip"
    
    # Install requirements
    print("📦 Installing/updating dependencies...")
    success, stdout, stderr = run_command(f"{pip_exe} install -r requirements.txt")
    if not success:
        print("❌ Failed to install requirements:")
        print(stderr)
        return
    
    print("✅ Dependencies installed!")
    print()
    
    # Get network information
    print("🚀 Starting the web server...")
    print("📍 Local access: http://localhost:5001")
    
    ip_address = get_ip_address()
    if ip_address:
        print(f"🌐 Network access: http://{ip_address}:5001")
    else:
        print("🌐 Network access: Check your IP address manually")
    
    print()
    print("Press Ctrl+C to stop the server")
    print()
    
    # Start the Flask application
    try:
        run_command(f"{python_exe} app.py", check=False)
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")

if __name__ == "__main__":
    main()
