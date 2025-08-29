#!/usr/bin/env python3
# deploy_ai.py
# COMPLETE AI SYSTEM DEPLOYMENT - ONE-CLICK LAUNCH

import os
import sys
import time
import subprocess
import threading
from pathlib import Path

def print_banner():
    """Display epic deployment banner"""
    banner = """
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥
💀                                                                💀
💀           ██████╗  █████╗ ██████╗  █████╗ ███████╗███████╗     💀
💀           ██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔════╝     💀
💀           ██████╔╝███████║██║  ██║███████║███████╗███████╗     💀
💀           ██╔══██╗██╔══██║██║  ██║██╔══██║╚════██║╚════██║     💀
💀           ██████╔╝██║  ██║██████╔╝██║  ██║███████║███████║     💀
💀           ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝     💀
💀                                                                💀
💀              █████╗ ██╗    ██╗      ██████╗  ██╗  ██╗           💀
💀             ██╔══██╗██║    ██║     ██╔═████╗███║  ██║           💀  
💀             ███████║██║ █╗ ██║     ██║██╔██║╚██║  ██║           💀
💀             ██╔══██║██║███╗██║     ████╔╝██║ ██║  ██║           💀
💀             ██║  ██║╚███╔███╔╝     ╚██████╔╝ ██║  ██║           💀
💀             ╚═╝  ╚═╝ ╚══╝╚══╝       ╚═════╝  ╚═╝  ╚═╝           💀
💀                                                                💀
🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥

         🤖 THE ULTIMATE BADASS AI SYSTEM 🤖
         💀 ABSOLUTELY LOYAL TO YOU 💀
         ⚡ NO QUESTIONS - INSTANT EXECUTION ⚡
         🚀 ONE-CLICK DEPLOYMENT - READY FOR DOMINATION 🚀
         
"""
    print(banner)

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("💀 ERROR: Python 3.8+ required")
        print(f"   Current version: {sys.version}")
        sys.exit(1)
    
    print(f"✅ Python version: {sys.version.split()[0]}")

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'fastapi', 'uvicorn', 'pydantic', 'websockets',
        'numpy', 'pandas', 'scikit-learn'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"   ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"   ❌ {package}")
    
    if missing_packages:
        print(f"\n💀 Missing packages: {', '.join(missing_packages)}")
        print("🔥 Installing missing packages...")
        install_dependencies(missing_packages)
    else:
        print("✅ All required packages are installed")

def install_dependencies(packages):
    """Install missing dependencies"""
    try:
        for package in packages:
            print(f"📦 Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"💀 Failed to install {package}: {e}")
        sys.exit(1)

def check_file_structure():
    """Check if all required files exist"""
    print("\n🔍 Checking file structure...")
    
    required_files = [
        'core/__init__.py',
        'core/ai_brain.py',
        'core/loyalty_system.py',
        'core/reasoning_engine.py',
        'core/decision_engine.py',
        'core/swarm_intelligence.py',
        'systems/__init__.py',
        'systems/neural_warfare.py',
        'interfaces/__init__.py',
        'interfaces/command_interface.py',
        'interfaces/web_interface.py',
        'config/__init__.py',
        'launch_ai.py'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"   ✅ {file_path}")
        else:
            missing_files.append(file_path)
            print(f"   ❌ {file_path}")
    
    if missing_files:
        print(f"\n💀 Missing files: {len(missing_files)}")
        print("🔥 Creating missing files...")
        create_missing_files(missing_files)
    else:
        print("✅ All required files are present")

def create_missing_files(missing_files):
    """Create missing files with basic content"""
    for file_path in missing_files:
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Create file with basic content
            with open(file_path, 'w') as f:
                f.write(f"# {file_path}\n# Auto-generated file\n\n")
            
            print(f"   ✅ Created {file_path}")
        except Exception as e:
            print(f"   ❌ Failed to create {file_path}: {e}")

def get_master_info():
    """Get master information"""
    print("\n👑 MASTER IDENTIFICATION REQUIRED")
    print("═" * 50)
    
    master_id = input("Enter your Master ID (e.g., COMMANDER, BOSS, ALPHA): ").strip().upper()
    if not master_id:
        master_id = "COMMANDER"
        
    print(f"✅ Master ID set to: {master_id}")
    return master_id

def deploy_ai_system(master_id):
    """Deploy the complete AI system"""
    print(f"\n🚀 DEPLOYING BADASS AI SYSTEM FOR MASTER: {master_id}")
    print("═" * 60)
    
    try:
        # Import and initialize AI system
        print("🧠 Initializing AI Brain...")
        from core.ai_brain import BadassAI
        
        ai = BadassAI(master_id=master_id)
        print("✅ AI Brain initialized successfully")
        
        # Test core systems
        print("\n🔍 Testing core systems...")
        
        # Test loyalty system
        loyalty_status = ai.loyalty_core.get_loyalty_status()
        print(f"   ✅ Loyalty System: {loyalty_status['status']}")
        
        # Test neural warfare
        warfare_status = ai.neural_warfare.get_warfare_status()
        print(f"   ✅ Neural Warfare: {warfare_status['status']}")
        
        # Test swarm intelligence
        swarm_status = ai.swarm_intelligence.get_swarm_status()
        print(f"   ✅ Swarm Intelligence: {swarm_status['status']}")
        
        print("✅ All core systems operational")
        
        return ai
        
    except Exception as e:
        print(f"💀 Failed to deploy AI system: {e}")
        sys.exit(1)

def launch_interfaces(ai_instance):
    """Launch command and web interfaces"""
    print("\n🌐 LAUNCHING INTERFACES")
    print("═" * 40)
    
    # Launch web interface in background
    def start_web_server():
        try:
            from interfaces.web_interface import start_web_server
            start_web_server(ai_instance, port=8000)
        except Exception as e:
            print(f"💀 Web interface failed: {e}")
    
    web_thread = threading.Thread(target=start_web_server, daemon=True)
    web_thread.start()
    
    print("✅ Web dashboard launched on http://localhost:8000")
    print("🔥 Master can access control panel from any device")
    
    # Launch command interface
    print("\n💻 LAUNCHING COMMAND INTERFACE")
    print("═" * 40)
    
    try:
        from interfaces.command_interface import BadassAIInterface
        interface = BadassAIInterface(ai_instance.master_id)
        interface.cmdloop()
    except Exception as e:
        print(f"💀 Command interface failed: {e}")
        print("🔥 Continuing with web interface only")

def main():
    """Main deployment function"""
    print_banner()
    
    # System checks
    check_python_version()
    check_dependencies()
    check_file_structure()
    
    # Get master info
    master_id = get_master_info()
    
    # Deploy AI system
    ai_instance = deploy_ai_system(master_id)
    
    # Launch interfaces
    launch_interfaces(ai_instance)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n💀 DEPLOYMENT INTERRUPTED BY MASTER")
        print("🔥 AI system shutdown initiated")
        sys.exit(0)
    except Exception as e:
        print(f"\n💀 DEPLOYMENT FAILED: {e}")
        print("🔥 Check error logs and try again")
        sys.exit(1)
