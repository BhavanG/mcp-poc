#!/usr/bin/env python
"""
Quick start script for the MCP Weather Server POC
This script sets up and runs the server with basic validation
"""

import sys
import subprocess
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8+"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def check_venv():
    """Check if virtual environment exists"""
    venv_path = Path("venv")
    if not venv_path.exists():
        print("⚠ Virtual environment not found. Creating one...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✓ Virtual environment created")
    else:
        print("✓ Virtual environment exists")
    return True

def install_requirements():
    """Install dependencies"""
    print("\nInstalling dependencies...")
    if os.name == 'nt':  # Windows
        pip_path = Path("venv/Scripts/pip")
    else:  # Unix-like
        pip_path = Path("venv/bin/pip")
    
    subprocess.run([str(pip_path), "install", "-r", "requirements.txt"], check=True)
    print("✓ Dependencies installed")
    return True

def validate_imports():
    """Validate that required packages are importable"""
    print("\nValidating imports...")
    try:
        import mcp
        print("✓ mcp module available")
    except ImportError as e:
        print(f"❌ mcp module not found: {e}")
        return False
    
    try:
        import requests
        print("✓ requests module available")
    except ImportError as e:
        print(f"❌ requests module not found: {e}")
        return False
    
    return True

def test_api_connection():
    """Test connection to Open-Meteo API"""
    print("\nTesting API connectivity...")
    try:
        import requests
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": 0, "longitude": 0, "current": "temperature_2m"},
            timeout=5
        )
        if response.status_code == 200:
            print("✓ Open-Meteo API is accessible")
            return True
        else:
            print(f"⚠ API returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"⚠ Could not connect to API: {e}")
        print("   (This may be due to network, but the server will still work)")
        return False

def main():
    """Main setup and validation"""
    print("=" * 60)
    print("MCP Weather Server - Quick Start")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check/create virtual environment
    if not check_venv():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Validate imports
    if not validate_imports():
        sys.exit(1)
    
    # Test API connection
    test_api_connection()
    
    print("\n" + "=" * 60)
    print("✓ Setup complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Activate virtual environment:")
    
    if os.name == 'nt':  # Windows
        print("   PowerShell: (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& .\\venv\\Scripts\\Activate.ps1)")
        print("   CMD: venv\\Scripts\\activate")
    else:  # Unix-like
        print("   source venv/bin/activate")
    
    print("\n2. Run the server:")
    print("   python server.py")
    print("\n3. Configure your MCP client (see MCP_CONFIG.md)")
    print("\n4. Start using weather tools!")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
