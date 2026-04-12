"""
Main entry point for Student RFID Scanner System
Handles configuration and launches all components
"""

import os
import sys
import subprocess
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_dependencies():
    """Check if all required packages are installed"""
    try:
        import serial
        import twilio
        import flask
        print("✓ All dependencies installed")
        return True
    except ImportError as e:
        print(f"✗ Missing dependency: {e}")
        print("Run: pip install -r flask_api/requirements.txt")
        return False

def create_directories():
    """Create necessary directories"""
    dirs = ['logs', 'data']
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"✓ Created {d}/ directory")

def main():
    """Main entry point"""
    print("\n" + "="*60)
    print("📱 Student RFID Scanner System")
    print("="*60 + "\n")
   
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
   
    # Create directories
    create_directories()
   
    # Check configuration
    if not os.path.exists('.env'):
        print("⚠️  .env file not found!")
        print("Create one from .env.example")
        sys.exit(1)
   
    # Menu
    print("\nSelect mode to run:\n")
    print("1. Scanner Mode (with LCD & SMS)")
    print("2. Flask API Server")
    print("3. Web Dashboard")
    print("4. All (Scanner + API)")
    print("5. Exit")
   
    choice = input("\nEnter choice (1-5): ").strip()
   
    if choice == '1':
        print("\n🚀 Starting RFID Scanner...")
        subprocess.run([sys.executable, 'scanner/rfid_scanner_enhanced.py'])
   
    elif choice == '2':
        print("\n🚀 Starting Flask API Server...")
        subprocess.run([sys.executable, 'flask_api/app.py'])
   
    elif choice == '3':
        print("\n🚀 Opening Web Dashboard...")
        import webbrowser
        webbrowser.open(f'file://{os.path.abspath("web_frontend/index.html")}')
   
    elif choice == '4':
        print("\n🚀 Starting Scanner and API (this terminal: API, new terminal: Scanner)")
        print("\nNote: Start API first, then scanner in another terminal")
        subprocess.run([sys.executable, 'flask_api/app.py'])
   
    elif choice == '5':
        print("Goodbye!")
        sys.exit(0)
   
    else:
        print("Invalid choice!")
        sys.exit(1)

if __name__ == '__main__':
    main()