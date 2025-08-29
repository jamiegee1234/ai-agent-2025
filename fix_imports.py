#!/usr/bin/env python3
# fix_imports.py
# Fix import issues and ensure system compatibility

import os
import sys
import shutil

def fix_import_issues():
    """Fix import issues in the AI system"""
    print("🔧 FIXING IMPORT ISSUES...")
    print("=" * 50)
    
    # Get current directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Create __init__.py files if they don't exist
    init_files = [
        'core/__init__.py',
        'systems/__init__.py',
        'interfaces/__init__.py',
        'config/__init__.py'
    ]
    
    for init_file in init_files:
        if not os.path.exists(init_file):
            with open(init_file, 'w') as f:
                f.write("# Auto-generated __init__.py\n")
            print(f"✅ Created {init_file}")
        else:
            print(f"✅ {init_file} already exists")
    
    # Fix import paths in core files
    print("\n🔍 Fixing import paths...")
    
    # Fix ai_brain.py imports
    ai_brain_path = 'core/ai_brain.py'
    if os.path.exists(ai_brain_path):
        with open(ai_brain_path, 'r') as f:
            content = f.read()
        
        # Replace problematic imports
        content = content.replace(
            'from core.loyalty_system import LoyaltyCore, MasterProtectionSystem',
            'from .loyalty_system import LoyaltyCore, MasterProtectionSystem'
        )
        content = content.replace(
            'from core.reasoning_engine import AdvancedReasoningEngine, ReasoningType',
            'from .reasoning_engine import AdvancedReasoningEngine, ReasoningType'
        )
        content = content.replace(
            'from core.decision_engine import AdvancedDecisionEngine, DecisionType',
            'from .decision_engine import AdvancedDecisionEngine, DecisionType'
        )
        content = content.replace(
            'from core.swarm_intelligence import SwarmIntelligenceCore',
            'from .swarm_intelligence import SwarmIntelligenceCore'
        )
        content = content.replace(
            'from systems.neural_warfare import NeuralWarfareSystem',
            'from ..systems.neural_warfare import NeuralWarfareSystem'
        )
        
        with open(ai_brain_path, 'w') as f:
            f.write(content)
        
        print("✅ Fixed ai_brain.py imports")
    
    # Create a simple launcher that handles imports correctly
    launcher_content = '''#!/usr/bin/env python3
# simple_launcher.py
# Simple launcher that handles imports correctly

import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

def main():
    """Launch the AI system"""
    print("🔥 LAUNCHING ENHANCED BADASS AI SYSTEM...")
    
    try:
        # Import and initialize AI system
        from core.ai_brain import BadassAI
        
        # Initialize AI
        ai = BadassAI(master_id="COMMANDER")
        print("✅ AI system initialized successfully")
        
        # Display status
        status = ai.get_status()
        print(f"🤖 AI Name: {status['ai_name']}")
        print(f"👑 Master: {status['master_id']}")
        print(f"💯 Loyalty: {status['loyalty_level']}%")
        print(f"🧠 Intelligence: {status['intelligence_level']}/150")
        
        # Test basic functionality
        print("\\n🧪 Testing basic functionality...")
        result = ai.master_command("test command")
        print(f"✅ Test command result: {result['status']}")
        
        print("\\n🎉 SYSTEM READY FOR MASTER COMMANDS!")
        print("🔥 Use the web interface or command interface for full control")
        
    except Exception as e:
        print(f"💀 LAUNCH FAILED: {e}")
        print("🔥 Check system configuration and try again")

if __name__ == "__main__":
    main()
'''
    
    with open('simple_launcher.py', 'w') as f:
        f.write(launcher_content)
    
    print("✅ Created simple_launcher.py")
    
    # Create a requirements checker
    requirements_checker = '''#!/usr/bin/env python3
# check_requirements.py
# Check if all required packages are installed

import subprocess
import sys

def check_package(package_name):
    """Check if a package is installed"""
    try:
        __import__(package_name)
        return True
    except ImportError:
        return False

def install_package(package_name):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    """Check and install required packages"""
    print("🔍 CHECKING REQUIRED PACKAGES...")
    print("=" * 50)
    
    required_packages = [
        'fastapi',
        'uvicorn',
        'pydantic',
        'websockets',
        'numpy',
        'pandas',
        'scikit-learn'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        if check_package(package):
            print(f"✅ {package} is installed")
        else:
            print(f"❌ {package} is missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\\n📦 Installing missing packages: {', '.join(missing_packages)}")
        for package in missing_packages:
            print(f"Installing {package}...")
            if install_package(package):
                print(f"✅ {package} installed successfully")
            else:
                print(f"💀 Failed to install {package}")
    else:
        print("\\n🎉 All required packages are installed!")
    
    print("\\n🔥 System requirements check complete!")

if __name__ == "__main__":
    main()
'''
    
    with open('check_requirements.py', 'w') as f:
        f.write(requirements_checker)
    
    print("✅ Created check_requirements.py")
    
    print("\\n🎯 IMPORT ISSUES FIXED!")
    print("🔥 Next steps:")
    print("   1. Run: python check_requirements.py")
    print("   2. Run: python simple_launcher.py")
    print("   3. If successful, run: python deploy_ai.py")

if __name__ == "__main__":
    fix_import_issues()
