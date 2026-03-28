#!/usr/bin/env python3
"""
Setup script for Jade application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    try:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing packages: {e}")
        return False

def main():
    """Main setup function"""
    print("Setting up Jade application...")
    
    # Check if we're in the jade directory
    if not os.path.exists("jade.py"):
        print("Please run this script from the jade directory")
        return False
    
    # Install requirements
    if not install_requirements():
        print("Failed to install requirements")
        return False
    
    print("Jade setup completed successfully!")
    print("To run Jade, execute: python jade.py")
    return True

if __name__ == "__main__":
    main()